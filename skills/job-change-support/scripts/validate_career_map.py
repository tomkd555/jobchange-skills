"""job-change-support: 経歴の一覧（career/map.json）の機械的な（非LLM）検証ツール。

標準ライブラリのみで、経歴の一覧を仕様と、利用者の書類（出典）に照らして検査する。
仕様の原本は references/career-map-format.md である。

一覧の文字列はすべて出典の引用である。引用が出典にあるかどうかは、NFKC で正規化し、
空白、改行、幅のない文字を無視して比べる。
出典の行にある項目（数値、英字の言葉、カタカナの言葉、名称。validate_document.py と同じ読み方）で、
同じ出典の引用にも outside にもないものは、行ごとに WARN とする。
会社の説明の行と、仕事をまたぐ要約の行は、仕事の行（entries）に入れず context に引用する。
仕事の行の引用が会社の説明の項目名（事業内容、設立、資本金、売上高、従業員数）で始まるときは WARN とする。

CLI:
    python validate_career_map.py <map.json> --source <出典> [--source <出典> ...] [--json]

出典のファイル名から .md を除いたものが、sources と quote の source が使う出典の名前である。
終了コード: 0 = PASS（ERROR 0件。WARN があっても PASS）、1 = FAIL（ERROR 1件以上）
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import sys
import unicodedata
from typing import Any, Mapping

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from field_catalog import is_date  # noqa: E402
from validate_company_index import ValidationResult  # noqa: E402
from validate_document import Source, extract, load_text, quote_in_source, split_lines  # noqa: E402

KNOWN_SCHEMA_VERSIONS = ("1.0", "1.1")
SOURCE_NAMES = ("resume", "cv", "chronology", "memo")
STATEMENT_FIELDS = (
    "period",
    "situation",
    "role",
    "task",
    "success_measure",
    "constraints",
    "result",
    "action",
    "other",
)
CONTEXT_KINDS = ("employer", "summary")
EMPLOYER_LABELS = ("事業内容", "設立", "資本金", "売上高", "従業員数")
_ENTRY_ID_RE = re.compile(r"^c[0-9]{2}$")
_EMPLOYER_LINE_RE = re.compile(
    rf"^[^0-9A-Za-zぁ-んァ-ヶ一-龠]*({'|'.join(EMPLOYER_LABELS)})(?![ぁ-んァ-ヶ一-龠])"
)


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _check_quote(
    item: Any,
    path: str,
    names: list[str],
    texts: Mapping[str, str],
    result: ValidationResult,
    quotes: dict[str, list[str]],
    keyed: tuple[str, tuple[str, ...]] | None = None,
    work: bool = True,
) -> None:
    """{quote, source} を検査し、出典にある引用を quotes に足す。

    keyed は (キー, 値の一覧) で、statements の field と context の kind の検査に使う。
    work が True の引用は仕事の行の label と statements のもので、会社の説明の項目名で始まれば WARN とする。
    """
    if not isinstance(item, dict):
        result.add_error(path, "オブジェクトで書く")
        return
    if keyed:
        key, values = keyed
        if key not in item:
            result.add_error(f"{path}.{key}", f"{key} は必須である")
        elif item[key] not in values:
            result.add_error(
                f"{path}.{key}", f"{key} は {', '.join(values)} のいずれかで書く"
            )
    quote, source = item.get("quote"), item.get("source")
    quote_ok = _is_nonempty_str(quote)
    if "quote" not in item:
        result.add_error(f"{path}.quote", "quote は必須である")
    elif not quote_ok:
        result.add_error(f"{path}.quote", "quote は空白以外の文字を含む文字列で書く")
    source_ok = False
    if "source" not in item:
        result.add_error(f"{path}.source", "source は必須である")
    elif not isinstance(source, str) or (names and source not in names):
        result.add_error(f"{path}.source", "source は sources にある名前で書く")
    else:
        source_ok = True
    if quote_ok and source_ok and source in texts:
        if quote_in_source(quote, texts[source]):
            quotes.setdefault(source, []).append(quote)
        else:
            result.add_error(f"{path}.quote", f"quote が出典 {source} にない: {quote}")
    if work and quote_ok:
        label = _EMPLOYER_LINE_RE.match(unicodedata.normalize("NFKC", quote))
        if label:
            result.add_warning(
                f"{path}.quote",
                f"「{label.group(1)}」で始まる会社の説明の行である。仕事の行から外し、context に kind employer で書く",
            )


def _check_outside(
    value: Any, names: list[str], texts: Mapping[str, str], result: ValidationResult
) -> dict[str, set[int]]:
    """outside を検査し、出典ごとの行番号の集合を返す。"""
    lines_by_source: dict[str, set[int]] = {}
    if not isinstance(value, dict):
        result.add_error("outside", "outside はオブジェクトで書く")
        return lines_by_source
    for name, numbers in value.items():
        path = f"outside.{name}"
        if names and name not in names:
            result.add_error(path, "出典の名前は sources にあるものを書く")
            continue
        if not isinstance(numbers, list):
            result.add_error(path, "行番号の配列で書く")
            continue
        last = len(split_lines(texts[name])) if name in texts else None
        for number in numbers:
            if not isinstance(number, int) or isinstance(number, bool) or number < 1:
                result.add_error(path, f"行番号は 1 以上の整数で書く: {number}")
            elif last is not None and number > last:
                result.add_error(
                    path, f"行番号が出典の最後の行（{last} 行目）を超えている: {number}"
                )
            else:
                lines_by_source.setdefault(name, set()).add(number)
    return lines_by_source


def _check_coverage(
    names: list[str],
    texts: Mapping[str, str],
    quotes: dict[str, list[str]],
    outside: dict[str, set[int]],
    result: ValidationResult,
) -> None:
    for name in dict.fromkeys(names):
        if name not in texts:
            continue
        # 引用ごとに分けて持ち、隣の引用とつながった言葉を読まない。
        held = [Source(quote) for quote in quotes.get(name, [])]
        for number, line in enumerate(split_lines(texts[name]), start=1):
            if number in outside.get(name, set()):
                continue
            missing: dict[str, Any] = {}
            for found in extract(unicodedata.normalize("NFKC", line)):
                if not any(quote.has(found) for quote in held):
                    missing.setdefault(found.text.casefold(), found)
            if missing:
                listed = "、".join(f"{m.kind}「{m.text}」" for m in missing.values())
                result.add_warning(
                    f"{name} {number} 行目",
                    f"{listed}が一覧の引用にも outside にもない",
                )


def validate(document: Any, texts: Mapping[str, str]) -> ValidationResult:
    """経歴の一覧を出典に照らして検査する。texts は出典の名前から、その本文への対応である。"""
    result = ValidationResult()
    if not isinstance(document, dict):
        result.add_error("$", "ルートはオブジェクトで書く")
        return result
    required = ("schema_version", "built_at", "sources", "entries", "outside")
    for key in required:
        if key not in document:
            result.add_error(key, f"{key} は必須である")

    if "schema_version" in document:
        version = document["schema_version"]
        if not isinstance(version, str):
            result.add_error("schema_version", "schema_version は文字列で書く")
        elif version not in KNOWN_SCHEMA_VERSIONS:
            result.add_warning(
                "schema_version", f"未知の schema_version である: {version}"
            )

    if "built_at" in document and not is_date(document["built_at"]):
        result.add_error("built_at", "built_at は YYYY-MM-DD の実在する日付で書く")

    names: list[str] = []
    if "sources" in document:
        value = document["sources"]
        if not isinstance(value, list) or not value:
            result.add_error("sources", "sources は 1 件以上の配列で書く")
        else:
            for name in value:
                if name not in SOURCE_NAMES:
                    result.add_error(
                        "sources",
                        f"出典の名前は {', '.join(SOURCE_NAMES)} のいずれかで書く: {name}",
                    )
                elif name in names:
                    result.add_error("sources", f"名前が重複している: {name}")
                else:
                    names.append(name)
                    if name not in texts:
                        result.add_error(
                            "sources", f"{name} の --source のファイルがない"
                        )

    if names:
        for name in texts:
            if name not in names:
                result.add_error(
                    "--source",
                    f"--source のファイル {name} の名前が sources にない。sources に書くか、指定をやめる",
                )

    quotes: dict[str, list[str]] = {}
    if "entries" in document:
        entries = document["entries"]
        if not isinstance(entries, list) or not entries:
            result.add_error("entries", "entries は 1 件以上の配列で書く")
            entries = []
        seen: set[str] = set()
        for i, entry in enumerate(entries):
            path = f"entries[{i}]"
            if not isinstance(entry, dict):
                result.add_error(path, "entries の要素はオブジェクトで書く")
                continue
            if "entry_id" not in entry:
                result.add_error(f"{path}.entry_id", "entry_id は必須である")
            elif not isinstance(entry["entry_id"], str) or not _ENTRY_ID_RE.fullmatch(
                entry["entry_id"]
            ):
                result.add_error(
                    f"{path}.entry_id", "entry_id は c と 2 桁の数字で書く"
                )
            elif entry["entry_id"] in seen:
                result.add_error(
                    f"{path}.entry_id", f"entry_id が重複している: {entry['entry_id']}"
                )
            else:
                seen.add(entry["entry_id"])
            if "label" not in entry:
                result.add_error(f"{path}.label", "label は必須である")
            else:
                _check_quote(
                    entry["label"], f"{path}.label", names, texts, result, quotes
                )
            if "period" not in entry:
                result.add_error(f"{path}.period", "period は必須である")
            elif entry["period"] is None:
                result.add_warning(
                    f"{path}.period",
                    "period が null である。書類に時期の記述がないか確認する",
                )
            else:
                _check_quote(
                    entry["period"],
                    f"{path}.period",
                    names,
                    texts,
                    result,
                    quotes,
                    work=False,
                )
            if "statements" not in entry:
                result.add_error(f"{path}.statements", "statements は必須である")
            elif not isinstance(entry["statements"], list):
                result.add_error(f"{path}.statements", "statements は配列で書く")
            else:
                for j, statement in enumerate(entry["statements"]):
                    _check_quote(
                        statement,
                        f"{path}.statements[{j}]",
                        names,
                        texts,
                        result,
                        quotes,
                        keyed=("field", STATEMENT_FIELDS),
                    )

    if "context" in document:
        context = document["context"]
        if not isinstance(context, list):
            result.add_error("context", "context は配列で書く")
            context = []
        for i, item in enumerate(context):
            _check_quote(
                item,
                f"context[{i}]",
                names,
                texts,
                result,
                quotes,
                keyed=("kind", CONTEXT_KINDS),
                work=False,
            )

    outside: dict[str, set[int]] = {}
    if "outside" in document:
        outside = _check_outside(document["outside"], names, texts, result)
    _check_coverage(names, texts, quotes, outside, result)
    return result


def format_report(result: ValidationResult, path: str) -> str:
    lines = [f"検証対象: {path}"]
    lines += result.errors + result.warnings
    lines.append(
        f"結果: {'PASS' if result.ok else 'FAIL'}（ERROR {len(result.errors)} 件、WARN {len(result.warnings)} 件）"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        with contextlib.suppress(AttributeError, ValueError):
            stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="経歴の一覧を、利用者の書類（出典）に照らして検証する"
    )
    parser.add_argument("path", help="経歴の一覧 career/map.json")
    parser.add_argument(
        "--source",
        action="append",
        default=[],
        help="出典のファイル career/sources/{resume,cv,chronology,memo}.md。一覧の sources に書いた名前と同じ数を指定する",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    result = ValidationResult()
    texts: dict[str, str] = {}
    for path in args.source:
        name = os.path.splitext(os.path.basename(path))[0]
        if name in texts:
            result.add_error("--source", f"--source のファイル名が重複している: {name}")
            continue
        try:
            texts[name] = load_text(path)
        except (OSError, ValueError) as e:
            result.add_error("--source", f"出典を読めない: {e}")
    if result.ok:
        try:
            document = json.loads(load_text(args.path))
        except (OSError, ValueError) as e:
            result.add_error("$", f"一覧を JSON として読めない: {e}")
        else:
            result = validate(document, texts)
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(format_report(result, args.path))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
