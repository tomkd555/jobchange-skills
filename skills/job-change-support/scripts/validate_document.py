"""job-change-support: 書き換えた応募書類の文章の機械的な（非LLM）検証ツール。

標準ライブラリのみで、書き換え後の文章にある数値と名称を、利用者が渡した元の文章と
依頼時のメモに照らして検査する。どちらにも書かれていない数値は ERROR とする。
どちらにも書かれていない言葉と名称は、応募先の資料（--target）にあれば WARN、なければ ERROR とする。
仕様の原本は references/procedure-documents.md である。

検査する項目は次の 4 種類である。文字は NFKC で正規化してから比べる。

    数値            算用数字と、その直後の助数詞。十・百・千・万・億・兆は値に掛ける。
                    助数詞は、COUNTERS とか月（空白を挟んでもよい）、数字に直接続く英字、
                    数字に直接続く漢字またはカタカナ 1 文字である。
                    漢数字は、直後に COUNTERS かか月がある場合に数値として読む。
                    「一」「万」「億」「兆」の 1 文字と、「十分」「十二分」は数値として読まない。
                    値と助数詞が同じか、値が同じで書き換え後に助数詞がなければ一致とする。
                    照合先の文章で数字と助数詞が改行で分かれていれば、1 つの数値として読む。
    英字の言葉      英字の並び。大文字と小文字を区別せず、同じ言葉があれば一致とする。
    カタカナの言葉  2 文字以上のカタカナの並び。資料の文中に含まれていれば一致とする。
    名称            法人格の直後にある名前、会社の法人格（株式会社など）の直前にある名前、
                    NAME_SUFFIXES で終わる漢字の言葉。資料の文中に含まれていれば一致とする。

CLI:
    python validate_document.py <書き換え後の文章> --original <元の文章> [--memo <メモ>]
        [--target <応募先の資料> ...] [--json]

終了コード: 0 = PASS（ERROR 0件。WARN があっても PASS）、1 = FAIL（ERROR 1件以上）
"""

from __future__ import annotations

import argparse
import contextlib
import itertools
import json
import os
import re
import sys
import unicodedata
from typing import Any, Iterator, NamedTuple, Sequence

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validate_company_index import ValidationResult  # noqa: E402

COUNTERS = "年月日週時分秒名人件社回倍割円歳台本個点位期校店種度次級段冊枚つ%"
NAME_SUFFIXES = (
    "大学院",
    "大学",
    "高等学校",
    "高校",
    "専門学校",
    "研究所",
    "銀行",
    "検定",
    "技術者",
    "士",
    "師",
    "賞",
)
# NAME_SUFFIXES の 1 文字の直後に来ると、名称の末尾にならない文字（士気、師走、賞与など）。
_NOT_AFTER_SUFFIX = {"士": "気官族道", "師": "走団範弟事", "賞": "与金品味状賛罰"}
# NAME_SUFFIXES の 1 文字で終わるが、名称を表さない言葉の末尾。
_NOT_NAME_ENDINGS = ("同士", "紳士", "受賞", "入賞", "授賞", "鑑賞", "観賞")
# 名前の前にも後ろにも付く法人格。
_COMPANY_FORMS = (
    "株式会社",
    "有限会社",
    "合同会社",
    "合資会社",
    "合名会社",
    "(株)",
    "(有)",
    "(同)",
)
# 名前の前に付く法人格。
_ENTITY_FORMS = (
    "一般社団法人",
    "公益社団法人",
    "一般財団法人",
    "公益財団法人",
    "社団法人",
    "財団法人",
    "学校法人",
    "医療法人",
    "社会福祉法人",
    "独立行政法人",
    "特定非営利活動法人",
)
# 漢数字に続くと数量を表さない言葉になる並び。
_NOT_QUANTITIES = ("十分", "十二分")

_SMALL_SCALES = {"十": 1, "百": 2, "千": 3}
_BIG_SCALES = {"万": 4, "億": 8, "兆": 12}
_KANJI_DIGITS = "〇一二三四五六七八九"
_KANJI_NUMERALS = _KANJI_DIGITS + "".join(_SMALL_SCALES) + "".join(_BIG_SCALES)
_KANJI = "一-鿿々"
_MONTHS = "[かヶヵカケ箇]月"
_NUMBER_RE = re.compile(
    r"(?<![0-9])(?P<int>[0-9]{1,3}(?:,[0-9]{3})+(?![0-9])|[0-9]+)(?:\.(?P<frac>[0-9]+))?"
    r"(?P<small>[十百千])?(?:[ \t]*(?P<big>[万億兆]))?"
    rf"(?:(?P<latin>[A-Za-z]+)|[ \t]*(?:(?P<months>{_MONTHS})|(?P<counter>[{COUNTERS}]))|(?P<attached>[{_KANJI}ァ-ヴ]))?"
)
_KANJI_NUMBER_RE = re.compile(
    rf"(?<![0-9{_KANJI_NUMERALS}])(?P<kanji>[{_KANJI_NUMERALS}]{{1,24}})"
    rf"(?:(?P<months>{_MONTHS})|(?P<counter>[{COUNTERS}]))"
)
_LATIN_RE = re.compile(r"[A-Za-z]+(?:\.[A-Za-z]+)*[+#]*")
_KATAKANA_RE = re.compile(r"[ァ-ヴー]{2,}")
_NAME_CHARS = rf"[{_KANJI}ァ-ヴーA-Za-z0-9&]"
_COMPANY_FORMS_RE = "|".join(re.escape(f) for f in _COMPANY_FORMS)
# 会社の法人格の直前に名前がある場合は、直後の言葉を名前として読まない。
_FORM_BEFORE_NAME_RE = re.compile(
    "(?:"
    + "|".join(_ENTITY_FORMS)
    + rf"|(?<!{_NAME_CHARS})(?:{_COMPANY_FORMS_RE}))[ \t]*({_NAME_CHARS}+)"
)
_NAME_BEFORE_FORM_RE = re.compile(rf"({_NAME_CHARS}{{1,30}}?)(?:{_COMPANY_FORMS_RE})")
_SUFFIX_NAME_RE = re.compile(
    rf"[{_KANJI}]{{1,12}}?(?:"
    + "|".join(
        s + (f"(?![{_NOT_AFTER_SUFFIX[s]}])" if s in _NOT_AFTER_SUFFIX else "")
        for s in NAME_SUFFIXES
    )
    + ")"
)
_WRAPPED_LINE_RE = re.compile(r"(?<=[^\x00-\x7f])\n(?=[^\x00-\x7f])")


class Item(NamedTuple):
    """文章から読み取った 1 件の数値または名称。"""

    kind: str
    text: str
    value: str = ""
    unit: str = ""


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def _scaled(int_part: str, frac: str, zeros: int) -> str:
    """小数点を zeros 桁だけ右へ移した値を、桁区切りと余分な 0 のない文字列で返す。"""
    frac = frac.ljust(zeros, "0")
    int_part = (int_part + frac[:zeros]).lstrip("0") or "0"
    frac = frac[zeros:].rstrip("0")
    return int_part + ("." + frac if frac else "")


def _kanji_value(numeral: str) -> int:
    """漢数字（位取りの「二〇二四」と、十から兆までを使う「一万二千」）を整数にする。"""
    total = section = current = 0
    for c in numeral:
        if c in _KANJI_DIGITS:
            current = current * 10 + _KANJI_DIGITS.index(c)
        elif c in _SMALL_SCALES:
            section += (current or 1) * 10 ** _SMALL_SCALES[c]
            current = 0
        else:
            total += (section + current or 1) * 10 ** _BIG_SCALES[c]
            section = current = 0
    return total + section + current


def _numbers(line: str) -> Iterator[tuple[re.Match[str], Item]]:
    for m in _NUMBER_RE.finditer(line):
        zeros = _SMALL_SCALES.get(m.group("small"), 0) + _BIG_SCALES.get(
            m.group("big"), 0
        )
        value = _scaled(m.group("int").replace(",", ""), m.group("frac") or "", zeros)
        if m.group("months"):
            unit = "か月"
        else:
            unit = (
                (m.group("latin") or "").casefold()
                or m.group("counter")
                or m.group("attached")
                or ""
            )
        yield m, Item("数値", re.sub(r"[ \t]", "", m.group()), value, unit)
    for m in _KANJI_NUMBER_RE.finditer(line):
        if m.group("kanji") in ("一", *_BIG_SCALES) or m.group() in _NOT_QUANTITIES:
            continue
        unit = "か月" if m.group("months") else m.group("counter")
        yield m, Item("数値", m.group(), str(_kanji_value(m.group("kanji"))), unit)


def _names(line: str) -> Iterator[Item]:
    for pattern in (_FORM_BEFORE_NAME_RE, _NAME_BEFORE_FORM_RE):
        for m in pattern.finditer(line):
            yield Item("名称", m.group(1))
    for m in _SUFFIX_NAME_RE.finditer(line):
        if len(m.group()) >= 3 and not m.group().endswith(_NOT_NAME_ENDINGS):
            yield Item("名称", m.group())


def _wrapped_numbers(lines: list[str]) -> Iterator[Item]:
    """数字と助数詞が次の行へ分かれた数値を返す。"""
    stripped = [line.strip() for line in lines]
    for head, tail in itertools.pairwise(stripped):
        joined = head + tail
        for m, item in _numbers(joined):
            groups = m.groupdict()
            digits = "kanji" if "kanji" in groups else "frac" if groups["frac"] else "int"
            # 数字そのものが 2 行に分かれた並びは、別々の数値である。
            if not m.end(digits) <= len(head) < m.end():
                continue
            # 漢字 1 文字と英字は次の行の言葉の先頭と区別できないので、助数詞と月だけをつなぐ。
            if not (groups["counter"] or groups["months"]):
                continue
            # 次の行が助数詞と同じ漢字で始まる言葉（人事部、年間）であれば、数値として読まない。
            starts_word = (
                m.start("counter") == len(head)
                and groups["counter"] not in "円%"
                and re.match(f"[{_KANJI}]", joined[m.end() :])
            )
            if not starts_word:
                yield item


def extract(line: str) -> list[Item]:
    """正規化済みの 1 行から、数値、英字の言葉、カタカナの言葉、名称をこの順に返す。"""
    items = [item for _, item in _numbers(line)]
    items += [Item("英字の言葉", m.group()) for m in _LATIN_RE.finditer(line)]
    items += [Item("カタカナの言葉", m.group()) for m in _KATAKANA_RE.finditer(line)]
    items += list(_names(line))
    return items


class Source:
    """照合先の文章。数値は値と助数詞ごとの書かれ方、英字の言葉は小文字にそろえた集合として持つ。"""

    def __init__(self, text: str) -> None:
        lines = _normalize(text).splitlines()
        # 行の途中で折り返された日本語の言葉を、1 つの言葉として探せるようにつなぐ。
        self.text = _WRAPPED_LINE_RE.sub("", "\n".join(lines)).casefold()
        self.numbers: dict[str, dict[str, str]] = {}
        self.words: set[str] = set()
        numbers = [item for line in lines for _, item in _numbers(line)]
        numbers += list(_wrapped_numbers(lines))
        for item in numbers:
            self.numbers.setdefault(item.value, {}).setdefault(item.unit, item.text)
        for line in lines:
            self.words.update(m.group().casefold() for m in _LATIN_RE.finditer(line))

    def has(self, item: Item) -> bool:
        if item.kind == "数値":
            units = self.numbers.get(item.value, {})
            return item.unit in units or (not item.unit and bool(units))
        if item.kind == "英字の言葉":
            return item.text.casefold() in self.words
        return item.text.casefold() in self.text


def validate(
    rewritten: str, original: str, memo: str = "", targets: Sequence[str] = ()
) -> ValidationResult:
    """書き換え後の文章を、元の文章とメモ、応募先の資料に照らして検査する。

    元の文章とメモのどちらにもない数値は ERROR になる。どちらにもない言葉と名称は、
    応募先の資料にあれば WARN、なければ ERROR になる。
    同じ項目は、最初に現れた行で 1 回だけ報告する。
    """
    result = ValidationResult()
    if not original.strip():
        result.add_error("--original", "元の文章が空である")
    if not rewritten.strip():
        result.add_error("$", "書き換え後の文章が空である")
    if result.errors:
        return result
    # 空行で分けて、元の文章の末尾とメモの先頭を 1 つの数値に読まない。
    career = Source(original + "\n\n" + memo)
    target = Source("\n\n".join(targets))
    seen: set[str] = set()
    for number, line in enumerate(_normalize(rewritten).splitlines(), start=1):
        for item in extract(line):
            key = item.text.casefold()
            if key in seen or career.has(item):
                continue
            seen.add(key)
            path = f"{number} 行目"
            if item.kind != "数値" and target.has(item):
                result.add_warning(
                    path,
                    f"{item.kind}「{item.text}」は応募先の資料から取られている。応募先について書く文で使う",
                )
                continue
            message = (
                f"{item.kind}「{item.text}」は、元の文章にもメモにも書かれていない"
            )
            written = sorted(career.numbers.get(item.value, {}).values())
            if written:
                message += (
                    f"（元の文章とメモでは「{'」「'.join(written)}」と書かれている）"
                )
            result.add_error(path, message)
    return result


def _json_strings(node: Any) -> Iterator[str]:
    if isinstance(node, dict):
        node = list(node.values())
    if isinstance(node, list):
        for child in node:
            yield from _json_strings(child)
    elif isinstance(node, str):
        yield node


_QUOTE_IGNORED_RE = re.compile(r"[\s\u200b-\u200d\u2060\ufeff]+")


def split_lines(text: str) -> list[str]:
    """文章を LF で行に分ける。行末の CR は除き、最後の LF の後の空の行は数えない。

    改ページ、U+2028、NEL は行の区切りにしないので、行番号はエディターの行と同じである。
    """
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return [line[:-1] if line.endswith("\r") else line for line in lines]


def quote_in_source(quote: str, text: str) -> bool:
    """引用が出典にあるかを返す。

    NFKC で正規化し、空白、改行、幅のない文字を無視して比べる。引用の両端が数値を切る位置は一致としない。
    引用が数字で始まるとき、直前が数字、「.」、「,」なら切っている。引用が数字で終わるとき、直後が数字、
    または数字が続く「.」、「,」なら切っている。切らない位置が 1 つでもあれば一致とする。
    """
    q = _QUOTE_IGNORED_RE.sub("", _normalize(quote))
    s = _QUOTE_IGNORED_RE.sub("", _normalize(text))
    if not q:
        return False
    start = s.find(q)
    while start != -1:
        end = start + len(q)
        cut_before = (
            q[0].isdigit()
            and start > 0
            and (s[start - 1].isdigit() or s[start - 1] in ".,")
        )
        after = s[end : end + 2]
        cut_after = q[-1].isdigit() and (
            after[:1].isdigit()
            or (after[:1] in (".", ",") and len(after) > 1 and after[1].isdigit())
        )
        if not (cut_before or cut_after):
            return True
        start = s.find(q, start + 1)
    return False


def load_text(path: str) -> str:
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def load_target(path: str) -> str:
    """応募先の資料を文章として読む。.json のファイルは、中の文字列を 1 行ずつ並べた文章にする。"""
    text = load_text(path)
    if path.lower().endswith(".json"):
        # 空行で分けて、隣の文字列とつながった言葉を読まない。
        return "\n\n".join(_json_strings(json.loads(text)))
    return text


def format_report(result: ValidationResult, path: str) -> str:
    lines = [f"検証対象: {path}"]
    lines += result.errors + result.warnings
    lines.append(
        f"結果: {'PASS' if result.ok else 'FAIL'}（ERROR {len(result.errors)} 件、WARN {len(result.warnings)} 件）"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="書き換えた応募書類の文章を、元の文章とメモに照らして検証する"
    )
    parser.add_argument("path", help="書き換え後の文章")
    parser.add_argument("--original", required=True, help="利用者が渡した元の文章")
    parser.add_argument("--memo", help="依頼時のメモ")
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="応募先の資料（posting-check.json、report.md）。複数回指定できる",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    with contextlib.suppress(AttributeError, ValueError):
        sys.stdout.reconfigure(encoding="utf-8")

    def read(load, path: str) -> str:
        try:
            return load(path)
        except (OSError, ValueError) as e:
            raise ValueError(f"{path}: {e}") from e

    try:
        rewritten = read(load_text, args.path)
        original = read(load_text, args.original)
        memo = read(load_text, args.memo) if args.memo else ""
        targets = [read(load_target, p) for p in args.target]
    except ValueError as e:
        result = ValidationResult()
        result.add_error("$", f"ファイルを読めない: {e}")
    else:
        result = validate(rewritten, original, memo, targets)
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(format_report(result, args.path))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
