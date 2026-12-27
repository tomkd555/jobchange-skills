"""job-change-support: 面接の回答の記録（interview/{範囲}/{質問 ID}.json）と台本の機械的な（非LLM）検証ツール。

標準ライブラリのみで、1 つの質問への回答の記録を、仕様と利用者のメモに照らして検査する。
--script を付けると、話す文に直した台本（interview/{範囲}/{質問 ID}.md）も検査する。
仕様の原本は references/interview-script-format.md である。質問と回答の型は
references/interview-question-templates.md、話し言葉の言い換えの表は references/spoken-style.md から読む。

メモと比べる項目は、validate_document.py と同じ 4 種類（数値、英字の言葉、カタカナの言葉、名称）である。
記録の要点（points）にあってメモにない項目は ERROR とする。台本の数値でメモにないものは ERROR、
台本の言葉と名称でメモにないものは、応募先の資料（--target）にあれば WARN、なければ ERROR とする。
質問の文にある言葉は、面接官の言葉なので比べない。

記録に音読の記録（read_aloud）があれば、日付、計った秒数、自分で確かめた点のキーを検査する。
計った秒数が型の上限の秒数を超えると WARN とする。

台本の話す文（「台本」と「追加で聞かれたら」の下の行）は、話し言葉として次を検査する。
    文末          「である」「だ」で終わる文は ERROR。です・ます体でない文末は WARN。
    行の形        箇条書き、表、引用の行は ERROR。
    言い換えの表  表の式に当たる言葉を、表の水準（ERROR か WARN）で示す。
    文の長さ      1 文が MAX_SENTENCE 文字を超えると WARN。
    記号          かっこ、中点、スラッシュ、矢印などの、声に出せない記号は WARN。
    同じ文末      同じ文末が REPEAT_LIMIT 文続くと WARN。
    全体の長さ    「台本」の文字数が、目安の秒数から求めた範囲の外にあると WARN。

CLI:
    python validate_script.py <record.json> --memo <memo.md> [--memo <ファイル> ...]
        [--script <script.md> [--target <応募先の資料> ...]] [--json]

終了コード: 0 = PASS（ERROR 0件。WARN があっても PASS）、1 = FAIL（ERROR 1件以上）
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from typing import Any, Callable, Sequence

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from field_catalog import is_date  # noqa: E402
from interview_catalog import (  # noqa: E402
    MEASURED_MAX,
    MEASURED_MIN,
    SECONDS_MAX,
    SECONDS_MIN,
    Catalog,
    StyleRule,
    Template,
    load_catalog,
    load_style,
)
from validate_company_index import ValidationResult  # noqa: E402
from validate_document import Source, extract, load_target, load_text, split_lines  # noqa: E402

KNOWN_SCHEMA_VERSIONS = ("1.0", "1.1")
COMMON_SCOPE = "common"
SCRIPT_HEADINGS = ("台本", "要点", "追加で聞かれたら")
_REQUIRED_HEADINGS = SCRIPT_HEADINGS[:2]
_SPOKEN_HEADINGS = ("台本", "追加で聞かれたら")
# 1 分に話す文字数の範囲。空白を除いて数える。根拠は references/spoken-style.md にある。
CHARS_PER_MINUTE_LOW = 250
CHARS_PER_MINUTE_HIGH = 300
# 1 文の文字数の上限。根拠は references/spoken-style.md にある。
MAX_SENTENCE = 60
# 同じ文末が続くと WARN にする文の数。
REPEAT_LIMIT = 3
# 要点の行数の上限。
MAX_CUES = 7

_CATALOG_ID_RE = re.compile(r"^S[0-9]{3}$")
_TABLE_ID_RE = re.compile(r"^Q[0-9]{2}$")
_OWN_ID_RE = re.compile(r"^X[0-9]{2}$")
_EPISODE_ID_RE = re.compile(r"^e[0-9]{3}$")
_POSTING_ID_RE = re.compile(r"^.+-[0-9]{8}-[0-9]{2}$")
_TITLE_RE = re.compile(r"^# \S")
_HEADER_RE = re.compile(
    r"^質問:\s*(?P<id>\S+)\s*/\s*型:\s*(?P<template>\S+)\s*/\s*範囲:\s*(?P<scope>\S+)\s*/\s*目安:\s*(?P<seconds>[0-9]+)\s*秒$"
)
# 数字の続く形は小数や負の数なので、箇条書きに数えない。
_LIST_LINE_RE = re.compile(r"^(?:[・•>|]|[-*+](?![0-9])|[0-9]+[.)](?![0-9]))")
_SENTENCE_END_RE = re.compile(r"[。!?]+")
_QUOTATION_RE = re.compile(r"「[^「」]*」|『[^『』]*』")
# 順序や理由の数を予告する言い方の数。事実の数値ではない。
_ANNOUNCED_COUNT_RE = re.compile(
    r"(?<![0-9.,一二三四五六七八九十百千万億兆〇])(?:[0-9]+|[一二三四五六七八九十]+)"
    r"(?=\s*(?:(?:つ|点)あります|つ目))"
)
_CLOSERS = "」』)】 \t"
_PLAIN_END_RE = re.compile(r"(?:である|であった|のだ|だった|だ)$")
_POLITE_END_RE = re.compile(
    r"(?:です|ます|ました|ません|でした|でしょう|ましょう|ください)(?:か|ね|よ|が|けれど|けれども)?$"
)
_ENDING_RE = re.compile(
    r"(?:と思います|ております|ています|ました|ません|でした|でしょう|ましょう|ください|です|ます)(?:か|ね|よ|が)?$"
)
_SYMBOL_RE = re.compile(r"[()\[\]{}<>【】〔〕〈〉《》・/→←⇒⇔⇨➡↑↓※=＝:;~〜*_#`]")
_SPACE_RE = re.compile(r"\s+")


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def length_range(seconds: int) -> tuple[int, int]:
    """目安の秒数から、台本の文字数の範囲（下限、上限）を返す。"""
    return seconds * CHARS_PER_MINUTE_LOW // 60, -(
        -seconds * CHARS_PER_MINUTE_HIGH // 60
    )


def open_elements(document: dict, template: Template) -> list[str]:
    """型の必須の要素のうち、要点がなく、話さないと決めてもいないもののキーを返す。"""
    left_out = document.get("left_out")
    left_out = (
        {k for k in left_out if isinstance(k, str)}
        if isinstance(left_out, list)
        else set()
    )
    points: dict[str, list] = {}
    elements = document.get("elements")
    for item in elements if isinstance(elements, list) else []:
        if (
            isinstance(item, dict)
            and isinstance(item.get("key"), str)
            and isinstance(item.get("points"), list)
        ):
            points.setdefault(item["key"], item["points"])
    return [
        e.key
        for e in template.elements
        if e.required and not points.get(e.key) and e.key not in left_out
    ]


def _check_key_list(
    document: dict,
    name: str,
    allowed: Sequence[str] | None,
    pattern: re.Pattern[str] | None,
    what: str,
    result: ValidationResult,
) -> list[str]:
    values = document.get(name)
    if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
        result.add_error(name, f"{name} は文字列の配列で書く")
        return []
    for value in values:
        if (allowed is not None and value not in allowed) or (
            pattern is not None and not pattern.match(value)
        ):
            result.add_error(name, f"{name} の「{value}」は{what}にない")
    if len(set(values)) != len(values):
        result.add_error(name, f"{name} に同じ値が 2 回ある")
    return values


def _check_read_aloud(
    document: dict, template: Template, catalog: Catalog, result: ValidationResult
) -> None:
    """音読の記録を検査する。read_aloud がないか null の記録は、まだ音読していない記録である。"""
    value = document.get("read_aloud")
    if value is None:
        return
    if not isinstance(value, dict):
        result.add_error("read_aloud", "read_aloud は null かオブジェクトで書く")
        return
    missing = [name for name in ("date", "seconds", "confirmed") if name not in value]
    for name in missing:
        result.add_error(f"read_aloud.{name}", f"read_aloud.{name} がない")
    if missing:
        return
    if not is_date(value["date"]):
        result.add_error(
            "read_aloud.date", "read_aloud.date は YYYY-MM-DD の実在する日付で書く"
        )
    seconds = value["seconds"]
    if seconds is not None:
        if not _is_int(seconds) or not MEASURED_MIN <= seconds <= MEASURED_MAX:
            result.add_error(
                "read_aloud.seconds",
                f"read_aloud.seconds は {MEASURED_MIN}〜{MEASURED_MAX} の整数か null で書く",
            )
        elif template.limit is not None and seconds > template.limit:
            result.add_warning(
                "read_aloud.seconds",
                f"計った時間 {seconds} 秒が、上限の {template.limit} 秒を超えている",
            )
    confirmed = value["confirmed"]
    if not isinstance(confirmed, list) or any(
        not isinstance(k, str) for k in confirmed
    ):
        result.add_error(
            "read_aloud.confirmed", "read_aloud.confirmed は文字列の配列で書く"
        )
        return
    allowed = {c.key for c in catalog.self_checks_for(template.template_id)}
    for key in confirmed:
        if key not in allowed:
            result.add_error(
                "read_aloud.confirmed",
                f"read_aloud.confirmed の「{key}」は、この型の自分で確かめる点にない",
            )
    if len(set(confirmed)) != len(confirmed):
        result.add_error(
            "read_aloud.confirmed", "read_aloud.confirmed に同じ値が 2 回ある"
        )


def _check_record(
    document: dict,
    stem: str | None,
    scope_dir: str | None,
    catalog: Catalog,
    result: ValidationResult,
) -> tuple[Template | None, list[tuple[str, str]]]:
    """記録の形を検査し、(回答の型, メモと比べる文字列の (パス, 文字列) の配列) を返す。"""
    strings: list[tuple[str, str]] = []
    required = (
        "schema_version",
        "question_id",
        "question",
        "template",
        "scope",
        "recorded_at",
        "updated_at",
        "seconds",
        "elements",
        "left_out",
        "settled",
        "episodes",
    )
    missing = [name for name in required if name not in document]
    for name in missing:
        result.add_error(name, f"{name} がない")
    if missing:
        return None, strings

    if document["schema_version"] not in KNOWN_SCHEMA_VERSIONS:
        result.add_warning(
            "schema_version",
            f"schema_version「{document['schema_version']}」は知らない版である",
        )

    question_id = document["question_id"]
    is_catalog = isinstance(question_id, str) and bool(
        _CATALOG_ID_RE.match(question_id)
    )
    is_table = isinstance(question_id, str) and bool(_TABLE_ID_RE.match(question_id))
    if not (
        is_catalog
        or is_table
        or (isinstance(question_id, str) and _OWN_ID_RE.match(question_id))
    ):
        result.add_error(
            "question_id",
            "question_id は S と 3 桁（辞書の質問）、Q と 2 桁（質問の表）、X と 2 桁（自分の質問）で書く",
        )
    elif stem is not None and question_id != stem:
        result.add_error(
            "question_id", f"question_id「{question_id}」がファイル名「{stem}」と違う"
        )
    question = catalog.questions.get(question_id) if is_catalog else None
    if is_catalog and question is None:
        result.add_error("question_id", f"質問「{question_id}」は辞書にない")

    if not _is_nonempty_str(document["question"]):
        result.add_error("question", "question は空でない文字列で書く")

    scope = document["scope"]
    if not isinstance(scope, str) or not (
        scope == COMMON_SCOPE or _POSTING_ID_RE.match(scope)
    ):
        result.add_error("scope", f"scope は {COMMON_SCOPE} か求人 ID で書く")
    else:
        if scope_dir is not None and scope != scope_dir:
            result.add_error(
                "scope", f"scope「{scope}」がフォルダー名「{scope_dir}」と違う"
            )
        if is_table and scope == COMMON_SCOPE:
            result.add_error("scope", "質問の表の質問（Q）の scope は求人 ID で書く")

    for name in ("recorded_at", "updated_at"):
        if not is_date(document[name]):
            result.add_error(name, f"{name} は YYYY-MM-DD の実在する日付で書く")

    seconds = document["seconds"]
    if not _is_int(seconds) or not SECONDS_MIN <= seconds <= SECONDS_MAX:
        result.add_error(
            "seconds", f"seconds は {SECONDS_MIN}〜{SECONDS_MAX} の整数で書く"
        )

    template_id = document["template"]
    template = (
        catalog.templates.get(template_id) if isinstance(template_id, str) else None
    )
    if template is None:
        result.add_error("template", f"型「{template_id}」は辞書にない")
    elif question is not None and question.template != template_id:
        result.add_error(
            "template", f"質問 {question_id} の型は「{question.template}」である"
        )

    _check_key_list(
        document, "episodes", None, _EPISODE_ID_RE, " e と 3 桁の数字の形", result
    )
    _check_key_list(
        document, "settled", tuple(catalog.checks), None, "確かめる点の表", result
    )
    if template is None:
        return None, strings
    left_out = _check_key_list(
        document, "left_out", template.keys, None, "型の要素", result
    )
    _check_read_aloud(document, template, catalog, result)

    elements = document["elements"]
    if not isinstance(elements, list):
        result.add_error("elements", "elements は配列で書く")
        return template, strings
    keys = [item.get("key") if isinstance(item, dict) else None for item in elements]
    if keys != list(template.keys):
        result.add_error(
            "elements",
            f"elements は型の要素 {', '.join(template.keys)} を、この順に 1 つずつ書く",
        )
    for i, item in enumerate(elements):
        path = f"elements[{i}]"
        if not isinstance(item, dict):
            result.add_error(path, "elements の要素はオブジェクトで書く")
            continue
        points = item.get("points")
        if not isinstance(points, list) or any(not _is_nonempty_str(p) for p in points):
            result.add_error(f"{path}.points", "points は空でない文字列の配列で書く")
            continue
        if points and item.get("key") in left_out:
            result.add_error(
                f"{path}.points",
                f"left_out にある要素「{item.get('key')}」に要点がある",
            )
        strings += [(f"{path}.points[{j}]", p) for j, p in enumerate(points)]
    for key in open_elements(document, template):
        element = template.element(key)
        result.add_warning(
            "elements", f"必須の要素「{element.label}」（{key}）の要点がまだない"
        )
    return template, strings


def _sections(
    script: str,
) -> tuple[list[tuple[str | None, int, str]], list[tuple[str, int]]]:
    """台本のファイルを (見出し, 行番号, 行) の配列と、見出しの (名前, 行番号) の配列に分ける。

    最初の見出しより前の行は見出しを None とする。「追加で聞かれたら」の「### 」の行は、追加の質問の文なので返さない。
    """
    known = {_normalize(h): h for h in SCRIPT_HEADINGS}
    lines: list[tuple[str | None, int, str]] = []
    order: list[tuple[str, int]] = []
    current: str | None = None
    for number, line in enumerate(split_lines(script), start=1):
        stripped = line.strip()
        if stripped.startswith("## "):
            name = stripped[3:].strip()
            current = known.get(_normalize(name), name)
            order.append((current, number))
            continue
        if stripped.startswith("### ") and current == "追加で聞かれたら":
            continue
        lines.append((current, number, line))
    return lines, order


def sentences(line: str) -> list[str]:
    """正規化済みの 1 行を文に分ける。句点、感嘆符、疑問符で区切り、行の終わりも文の終わりとする。"""
    quoted = [m.span() for m in _QUOTATION_RE.finditer(line)]
    parts, start = [], 0
    for m in _SENTENCE_END_RE.finditer(line):
        if any(begin < m.start() < end for begin, end in quoted):
            continue
        parts.append(line[start : m.start()])
        start = m.end()
    parts.append(line[start:])
    return [s.strip() for s in parts if s.strip()]


def spoken_length(script: str) -> int:
    """「台本」の下の行の文字数を、空白を除いて返す。"""
    lines, _ = _sections(script)
    return sum(
        len(_SPACE_RE.sub("", _normalize(line)))
        for heading, _, line in lines
        if heading == "台本"
    )


def _check_form(script: str, document: dict, result: ValidationResult) -> None:
    lines = split_lines(script)
    filled = [(i, line) for i, line in enumerate(lines, start=1) if line.strip()]
    if not filled:
        result.add_error("--script", "台本が空である")
        return
    if not _TITLE_RE.match(filled[0][1]):
        result.add_error(
            f"{filled[0][0]} 行目", "台本の最初の行は「# {質問}」の形で書く"
        )
    header = None
    for number, line in filled:
        if line.strip().startswith("## "):
            break
        match = _HEADER_RE.match(_normalize(line.strip()))
        if match and header is None:
            header = match
            for name, key in (
                ("id", "question_id"),
                ("template", "template"),
                ("scope", "scope"),
            ):
                if header.group(name) != _normalize(str(document.get(key))):
                    result.add_error(
                        f"{number} 行目",
                        f"台本の {key}「{header.group(name)}」が記録の「{document.get(key)}」と違う",
                    )
            if int(header.group("seconds")) != document.get("seconds"):
                result.add_error(
                    f"{number} 行目",
                    f"台本の目安 {header.group('seconds')} 秒が記録の seconds と違う",
                )
        elif number != filled[0][0]:
            result.add_error(
                f"{number} 行目",
                "最初の見出しの前には、題と「質問: …」の行だけを書く",
            )
    if header is None:
        result.add_error(
            "--script",
            "見出しの前に「質問: {ID} / 型: {型} / 範囲: {範囲} / 目安: {n} 秒」の行を書く",
        )

    _, order = _sections(script)
    last = -1
    seen: set[str] = set()
    for name, number in order:
        if name not in SCRIPT_HEADINGS:
            result.add_error(f"{number} 行目", f"見出し「{name}」は固定の見出しにない")
            continue
        index = SCRIPT_HEADINGS.index(name)
        if name in seen or index < last:
            result.add_error(
                f"{number} 行目",
                f"見出しは {'、'.join(SCRIPT_HEADINGS)} の順に、1 回ずつ書く",
            )
        seen.add(name)
        last = max(last, index)
    for name in _REQUIRED_HEADINGS:
        if name not in seen:
            result.add_error("--script", f"見出し「{name}」がない")


def _check_facts(
    script: str,
    memo: Source,
    question: Source,
    target: Source,
    result: ValidationResult,
) -> None:
    lines, _ = _sections(script)
    seen: set[str] = set()
    for heading, number, line in lines:
        if heading is None:
            continue  # 題と、質問の ID の行は比べない
        for item in extract(_ANNOUNCED_COUNT_RE.sub("", _normalize(line))):
            key = item.text.casefold()
            if key in seen or memo.has(item):
                continue
            if item.kind != "数値" and question.has(item):
                continue
            seen.add(key)
            path = f"{number} 行目"
            if item.kind != "数値" and target.has(item):
                result.add_warning(
                    path,
                    f"{item.kind}「{item.text}」は応募先の資料にだけある。応募先について話す文で使う",
                )
            else:
                result.add_error(
                    path, f"{item.kind}「{item.text}」はメモに書かれていない"
                )


def _check_spoken(
    script: str, seconds: Any, rules: Sequence[StyleRule], result: ValidationResult
) -> None:
    lines, _ = _sections(script)
    spoken = [
        (h, n, _normalize(line).strip())
        for h, n, line in lines
        if h in _SPOKEN_HEADINGS and line.strip()
    ]
    if not any(h == "台本" for h, _, _ in spoken):
        result.add_error("--script", "見出し「台本」の下に話す文がない")

    reported: set[str] = set()
    endings: list[tuple[int, str]] = []
    for heading, number, line in spoken:
        path = f"{number} 行目"
        if _LIST_LINE_RE.match(line):
            result.add_error(path, "箇条書き、表、引用の行は話せない。話す文で書く")
            continue
        for rule in rules:
            if rule.avoid in reported:
                continue
            if rule.pattern.search(line):
                reported.add(rule.avoid)
                message = f"面接で話す言い方でない（{rule.avoid}）。言い換え: {rule.say_instead}"
                (result.add_error if rule.level == "ERROR" else result.add_warning)(
                    path, message
                )
        symbols = sorted(set(_SYMBOL_RE.findall(line)))
        if symbols:
            result.add_warning(
                path, f"声に出せない記号がある（{' '.join(symbols)}）。言葉で話す"
            )
        for sentence in sentences(line):
            tail = sentence.rstrip(_CLOSERS + "。!?")
            if _PLAIN_END_RE.search(tail):
                result.add_error(path, f"文末が「です・ます」でない: 「…{tail[-12:]}」")
            elif not _POLITE_END_RE.search(tail):
                result.add_warning(
                    path, f"文末が「です・ます」で終わっていない: 「…{tail[-12:]}」"
                )
            length = len(_SPACE_RE.sub("", sentence))
            if length > MAX_SENTENCE:
                result.add_warning(
                    path,
                    f"1 文が {length} 文字ある。{MAX_SENTENCE} 文字以内の文に分ける",
                )
            if heading == "台本":
                m = _ENDING_RE.search(tail)
                endings.append((number, m.group() if m else ""))

    run = 1
    for i in range(1, len(endings)):
        run = run + 1 if endings[i][1] and endings[i][1] == endings[i - 1][1] else 1
        if run == REPEAT_LIMIT:
            result.add_warning(
                f"{endings[i][0]} 行目",
                f"文末「{endings[i][1]}」が {REPEAT_LIMIT} 文続いている。文末を変える",
            )

    if _is_int(seconds) and SECONDS_MIN <= seconds <= SECONDS_MAX:
        low, high = length_range(seconds)
        count = spoken_length(script)
        if count and not low <= count <= high:
            result.add_warning(
                "台本",
                f"「台本」は {count} 文字ある。目安の {seconds} 秒は {low}〜{high} 文字である",
            )


def _check_cues(script: str, result: ValidationResult) -> None:
    lines, _ = _sections(script)
    cues = [(n, line.strip()) for h, n, line in lines if h == "要点" and line.strip()]
    for number, line in cues:
        if not line.startswith("- "):
            result.add_error(f"{number} 行目", "要点は「- 」で始まる行で書く")
    if any(h == "要点" for h, _ in _sections(script)[1]) and not cues:
        result.add_warning("要点", "見出し「要点」の下に行がない")
    if len(cues) > MAX_CUES:
        result.add_warning(
            "要点", f"要点が {len(cues)} 行ある。{MAX_CUES} 行以内にする"
        )


def validate(
    document: Any,
    memos: Sequence[str],
    stem: str | None = None,
    scope_dir: str | None = None,
    script: str | None = None,
    targets: Sequence[str] = (),
    catalog: Catalog | None = None,
    rules: Sequence[StyleRule] | None = None,
) -> ValidationResult:
    """回答の記録をメモに照らして検査する。script を渡すと、台本も検査する。

    stem は記録のファイル名から .json を除いたもの、scope_dir は記録のあるフォルダーの名前である。
    None のときは、それぞれ question_id、scope との比較を省く。
    """
    result = ValidationResult()
    if not isinstance(document, dict):
        result.add_error("$", "ルートはオブジェクトで書く")
        return result
    if not "".join(memos).strip():
        result.add_error("--memo", "メモのファイルが空である")
        return result
    catalog = catalog or load_catalog()
    # 空行で分けて、あるファイルの末尾と次のファイルの先頭を 1 つの数値に読まない。
    memo = Source("\n\n".join(memos))
    _, strings = _check_record(document, stem, scope_dir, catalog, result)
    for path, text in strings:
        seen: set[str] = set()
        for item in extract(_normalize(text)):
            if item.text.casefold() in seen or memo.has(item):
                continue
            seen.add(item.text.casefold())
            result.add_error(path, f"{item.kind}「{item.text}」はメモに書かれていない")
    if script is not None:
        _check_form(script, document, result)
        question = Source(
            document.get("question")
            if isinstance(document.get("question"), str)
            else ""
        )
        _check_facts(script, memo, question, Source("\n\n".join(targets)), result)
        _check_spoken(
            script,
            document.get("seconds"),
            load_style() if rules is None else rules,
            result,
        )
        _check_cues(script, result)
    return result


def format_report(
    result: ValidationResult, path: str, length: dict | None = None
) -> str:
    lines = [f"検証対象: {path}"]
    lines += result.errors + result.warnings
    if length is not None:
        target = "" if length["seconds"] is None else f"、目安 {length['seconds']} 秒"
        lines.append(f"台本: {length['characters']} 字{target}")
    lines.append(
        f"結果: {'PASS' if result.ok else 'FAIL'}（ERROR {len(result.errors)} 件、WARN {len(result.warnings)} 件）"
    )
    return "\n".join(lines)


def _load(loader: Callable[[str], str], path: str) -> str:
    """読めないファイルの名前を、例外の文に加える。"""
    try:
        return loader(path)
    except (OSError, ValueError) as e:
        raise ValueError(f"{path}: {e}") from e


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(
        description="面接の回答の記録を、利用者のメモに照らして検証する。--script で台本も検証する"
    )
    parser.add_argument("path", help="回答の記録 interview/{範囲}/{質問 ID}.json")
    parser.add_argument(
        "--memo",
        action="append",
        required=True,
        help="利用者のメモ interview/{範囲}/{質問 ID}.memo.md。材料にしたエピソードの回答のファイルと書類も指定でき、複数回指定できる",
    )
    parser.add_argument("--script", help="台本 interview/{範囲}/{質問 ID}.md")
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="応募先の資料（posting-check.json、report.md）。--script と使い、複数回指定できる",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    result = ValidationResult()
    length = None
    if args.target and not args.script:
        result.add_error("--target", "--target は --script と一緒に指定する")
    else:
        try:
            document = json.loads(load_text(args.path))
        except (OSError, ValueError) as e:
            result.add_error("$", f"記録を JSON として読めない: {e}")
        else:
            try:
                memos = [_load(load_text, p) for p in args.memo]
                script = _load(load_text, args.script) if args.script else None
                targets = [_load(load_target, p) for p in args.target]
                catalog = load_catalog()
                rules = load_style()
            except (OSError, ValueError) as e:
                result.add_error("$", f"ファイルを読めない: {e}")
            else:
                path = os.path.abspath(args.path)
                stem = os.path.splitext(os.path.basename(path))[0]
                scope_dir = os.path.basename(os.path.dirname(path))
                result = validate(
                    document, memos, stem, scope_dir, script, targets, catalog, rules
                )
                if script is not None:
                    seconds = (
                        document.get("seconds") if isinstance(document, dict) else None
                    )
                    length = {
                        "characters": spoken_length(script),
                        "seconds": seconds if _is_int(seconds) else None,
                    }
    if args.json:
        report = {**result.to_dict(), **(length or {})}
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_report(result, args.path, length))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
