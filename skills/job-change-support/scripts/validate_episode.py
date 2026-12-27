"""job-change-support: エピソードの記録（episodes/{エピソード ID}.json）とメモの機械的な（非LLM）検証ツール。

標準ライブラリのみで、1 件のエピソードの記録を仕様と利用者の回答に照らして検査する。
--notes を付けると、求人ごとのメモ（talks/{求人 ID}/{NN}-{エピソード ID}.md）も検査する。
仕様の原本は references/episode-format.md である。

schema 1.1 の記録は、行動ごとの深掘りの層（basis、obstacle）と別の観点（angles）を必須とする。
schema 1.0 の記録にこれらがなければ WARN とし、聞き取りで尋ねるよう促す。
schema 1.2 の記録は、1.1 の必須の項目に加えて、書類から記録した項目（career_entry、from_document）を必須とする。
1.0 と 1.1 の記録は、この 2 つの項目がなくても通る。
schema 1.3 の記録は、整理と深掘りを別の手順で書く。1.2 の必須の項目に加えて、深掘りの進み具合（deep_dive）と
行動ごとの具体的な進め方（detail）を必須とする。別の観点は 6 種類（others、alternatives、second_scene、
premise、own_part、trigger）になり、まだ尋ねていない観点は書かなくてよい。not_recalled には、行動の層
（actions[0].basis の形）と別の観点（angles.others の形）も書ける。null で not_recalled にない項目は
「まだ尋ねていない」項目で、その項目を含むまとまりが deep_dive.rounds にあるときだけ WARN とする。

回答と比べる項目は、validate_document.py と同じ 4 種類（数値、英字の言葉、カタカナの言葉、名称）である。
記録の文字列にあって回答にない項目は ERROR とする。メモの数値で回答にないものは ERROR、
メモの言葉と名称で回答にないものは、応募先の資料（--target）にあれば WARN、なければ ERROR とする。

回答の「> {書類名}: {引用}」の行は、書類の文を引用した行である（書き方は references/episode-format.md）。
利用者のメモの行は、書類名を「メモ」として引用する。
引用は、NFKC で正規化し空白、改行、幅のない文字を無視して、--source の書類のどれかにあるかを調べる。
引用の行は回答の一部なので、その中の項目は記録とメモとの比較で回答にあるものとして扱う。

CLI:
    python validate_episode.py <episode.json> --answers <answers.md>
        [--source <書類> ...] [--notes <notes.md> [--target <応募先の資料> ...]] [--json]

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
from typing import Any, Iterator, Sequence

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from field_catalog import is_date  # noqa: E402
from validate_company_index import ValidationResult  # noqa: E402
from validate_document import (  # noqa: E402
    Item,
    Source,
    extract,
    load_target,
    load_text,
    quote_in_source,
    split_lines,
)

KNOWN_SCHEMA_VERSIONS = ("1.0", "1.1", "1.2", "1.3")
STAGED_VERSIONS = ("1.3",)
DOCUMENT_VERSIONS = ("1.2", "1.3")
THEMES = ("success", "failure", "hardest", "requirement", "other", "work")
NULLABLE_FIELDS = (
    "period",
    "situation",
    "role",
    "task",
    "success_measure",
    "constraints",
    "result",
    "lesson",
)
ANGLES = ("others", "alternatives", "second_scene")
ANGLES_STAGED = (*ANGLES, "premise", "own_part", "trigger")
LAYER_FIELDS = ("basis", "obstacle")
LAYERS_STAGED = ("detail", "reason", "basis", "obstacle")
# 深掘りのまとまり（deep_dive.rounds）と、まとまりごとに尋ねる項目。手順 references/procedure-episode-deep-dive.md と同じにする。
ROUNDS = ("focus", "result", "judgement", "actions")
ROUND_FIELDS = {"result": ("success_measure",), "judgement": ("constraints", "lesson")}
ROUND_ANGLES = {
    "result": ("premise", "own_part", "others"),
    "judgement": ("trigger", "alternatives", "second_scene"),
}
FOCUS_LAYERS = LAYERS_STAGED
OTHER_ACTION_LAYERS = ("reason", "basis", "obstacle")
DEEP_FIELDS = tuple(name for names in ROUND_FIELDS.values() for name in names)
NOTE_HEADINGS = (
    "SITUATION（状況）",
    "TASK（タスク）",
    "ACTION（アクション）",
    "RESULT（結果）",
    "学び",
    "深掘り",
    "別の観点",
)
CRITERION_PREFIX = "応募先の評価基準:"
_REQUIRED_HEADINGS = NOTE_HEADINGS[:4]
_OPTIONAL_HEADINGS = NOTE_HEADINGS[4:]
DOCUMENT_NAMES = ("履歴書", "職務経歴書", "経歴の箇条書き", "メモ")
_EPISODE_ID_RE = re.compile(r"^e[0-9]{3}$")
_ENTRY_ID_RE = re.compile(r"^c[0-9]{2}$")
_LAYER_KEY_RE = re.compile(
    rf"^actions\[(0|[1-9][0-9]*)\]\.({'|'.join(LAYERS_STAGED)})$"
)
_ANGLE_KEY_RE = re.compile(rf"^angles\.({'|'.join(ANGLES_STAGED)})$")
_QUOTE_LINE_RE = re.compile(rf"^>\s*({'|'.join(DOCUMENT_NAMES)})\s*:\s*(.+)$")
_TITLE_RE = re.compile(r"^# \S")


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _is_text_or_null(value: Any) -> bool:
    return value is None or _is_nonempty_str(value)


def _check_object_list(
    document: dict,
    key: str,
    rules: dict[str, str],
    result: ValidationResult,
    min_items: int,
) -> list[tuple[str, str]]:
    """オブジェクトの配列 key を検査し、検査を通った文字列を (パス, 文字列) で返す。

    rules はフィールド名から "text"（空白以外の文字を含む文字列）または "text_or_null" への対応である。
    """
    strings: list[tuple[str, str]] = []
    items = document[key]
    if not isinstance(items, list) or len(items) < min_items:
        need = "1 件以上の配列" if min_items else "配列"
        result.add_error(key, f"{key} は{need}で書く")
        return strings
    for i, item in enumerate(items):
        path = f"{key}[{i}]"
        if not isinstance(item, dict):
            result.add_error(path, f"{key} の要素はオブジェクトで書く")
            continue
        for name, rule in rules.items():
            value = item.get(name)
            if name not in item:
                result.add_error(f"{path}.{name}", f"{name} は必須である")
            elif rule == "text" and not _is_nonempty_str(value):
                result.add_error(
                    f"{path}.{name}", f"{name} は空白以外の文字を含む文字列で書く"
                )
            elif rule == "text_or_null" and not _is_text_or_null(value):
                result.add_error(
                    f"{path}.{name}",
                    f"{name} は空白以外の文字を含む文字列か null で書く",
                )
            elif value is not None:
                strings.append((f"{path}.{name}", value))
    return strings


def _check_old_layers(actions: Any, result: ValidationResult) -> list[tuple[str, str]]:
    """schema 1.0 の行動にある深掘りの層だけを検査し、回答と比べる文字列を返す。"""
    strings: list[tuple[str, str]] = []
    if not isinstance(actions, list):
        return strings
    for i, item in enumerate(actions):
        if not isinstance(item, dict):
            continue
        for name in LAYER_FIELDS:
            if name not in item:
                continue
            value = item[name]
            if not _is_text_or_null(value):
                result.add_error(
                    f"actions[{i}].{name}",
                    f"{name} は空白以外の文字を含む文字列か null で書く",
                )
            elif value is not None:
                strings.append((f"actions[{i}].{name}", value))
    return strings


def _lacks_deep_dive(document: dict) -> bool:
    """深掘りの層か別の観点が記録にないとき True を返す。"""
    if "angles" not in document:
        return True
    actions = document.get("actions")
    if not isinstance(actions, list):
        return False
    return any(
        isinstance(a, dict) and any(name not in a for name in LAYER_FIELDS)
        for a in actions
    )


def _check_angles(
    angles: Any, result: ValidationResult, staged: bool = False
) -> list[tuple[str, str]]:
    """別の観点（angles）を検査し、回答と比べる文字列を返す。

    staged（schema 1.3）のときは、6 種類の観点を 0 件以上、それぞれ 1 回まで書ける。
    """
    strings: list[tuple[str, str]] = []
    known = ANGLES_STAGED if staged else ANGLES
    if staged:
        if not isinstance(angles, list):
            result.add_error("angles", "angles は配列で書く")
            return strings
    elif not isinstance(angles, list) or not 2 <= len(angles) <= 3:
        result.add_error("angles", "angles は 2〜3 件の配列で書く")
        return strings
    seen: set[str] = set()
    for i, item in enumerate(angles):
        path = f"angles[{i}]"
        if not isinstance(item, dict):
            result.add_error(path, "angles の要素はオブジェクトで書く")
            continue
        angle = item.get("angle")
        if angle not in known:
            result.add_error(
                f"{path}.angle", f"angle は {', '.join(known)} のいずれかで書く"
            )
        elif angle in seen:
            result.add_error(f"{path}.angle", f"angle が重複している: {angle}")
        else:
            seen.add(angle)
        if "answer" not in item:
            result.add_error(f"{path}.answer", "answer は必須である")
        elif not _is_text_or_null(item["answer"]):
            result.add_error(
                f"{path}.answer", "answer は空白以外の文字を含む文字列か null で書く"
            )
        elif item["answer"] is not None:
            strings.append((f"{path}.answer", item["answer"]))
    return strings


def _rules_version(document: dict) -> Any:
    """記録の検査に使う版を返す。未知の版の文字列は、最も新しい版の記録として検査する。"""
    version = document.get("schema_version")
    if isinstance(version, str) and version not in KNOWN_SCHEMA_VERSIONS:
        return KNOWN_SCHEMA_VERSIONS[-1]
    return version


def _check_record(
    document: dict, stem: str | None, result: ValidationResult
) -> list[tuple[str, str]]:
    """記録のフィールドを検査し、回答と比べる文字列を (パス, 文字列) で返す。"""
    required = (
        "schema_version",
        "episode_id",
        "recorded_at",
        "theme",
        "headline",
        *NULLABLE_FIELDS,
        "actions",
        "confidential",
        "not_recalled",
    )
    missing = [key for key in required if key not in document]
    for key in missing:
        result.add_error(key, f"{key} は必須である")
    present = set(required) - set(missing)
    strings: list[tuple[str, str]] = []

    if "schema_version" in present:
        version = document["schema_version"]
        if not isinstance(version, str):
            result.add_error("schema_version", "schema_version は文字列で書く")
        elif version not in KNOWN_SCHEMA_VERSIONS:
            result.add_warning(
                "schema_version", f"未知の schema_version である: {version}"
            )

    if "episode_id" in present:
        episode_id = document["episode_id"]
        if not isinstance(episode_id, str) or not _EPISODE_ID_RE.fullmatch(episode_id):
            result.add_error("episode_id", "episode_id は e と 3 桁の数字で書く")
        elif stem is not None and episode_id != stem:
            result.add_error(
                "episode_id",
                f"episode_id がファイル名と異なる: {episode_id}（ファイル名は {stem}.json）",
            )

    if "recorded_at" in present and not is_date(document["recorded_at"]):
        result.add_error(
            "recorded_at", "recorded_at は YYYY-MM-DD の実在する日付で書く"
        )

    if "theme" in present and document["theme"] not in THEMES:
        result.add_error("theme", f"theme は {', '.join(THEMES)} のいずれかで書く")

    if "headline" in present:
        if _is_nonempty_str(document["headline"]):
            strings.append(("headline", document["headline"]))
        else:
            result.add_error("headline", "headline は空白以外の文字を含む文字列で書く")

    nulls: list[str] = []
    for key in NULLABLE_FIELDS:
        if key not in present:
            continue
        value = document[key]
        if value is None:
            nulls.append(key)
        elif _is_nonempty_str(value):
            strings.append((key, value))
        else:
            result.add_error(key, f"{key} は空白以外の文字を含む文字列か null で書く")

    version = _rules_version(document)
    deep = version != "1.0"
    staged = version in STAGED_VERSIONS
    if "actions" in present:
        rules = {"did": "text", "reason": "text_or_null"}
        if staged:
            rules = {"did": "text", **{name: "text_or_null" for name in LAYERS_STAGED}}
        elif deep:
            rules.update({name: "text_or_null" for name in LAYER_FIELDS})
        strings += _check_object_list(document, "actions", rules, result, 1)
        if not deep:
            strings += _check_old_layers(document["actions"], result)
    if "angles" in document:
        strings += _check_angles(document["angles"], result, staged)
    elif deep:
        result.add_error("angles", "angles は必須である")
    if not deep and _lacks_deep_dive(document):
        result.add_warning(
            "schema_version",
            "schema 1.0 の記録で、深掘りの層（basis、obstacle）か別の観点（angles）がない。深掘りの手順が、この記録を schema 1.3 に書き直す",
        )
    if "confidential" in present:
        strings += _check_object_list(
            document,
            "confidential",
            {"item": "text", "say_instead": "text_or_null"},
            result,
            0,
        )

    if "not_recalled" in present:
        names = document["not_recalled"]
        if not isinstance(names, list):
            result.add_error("not_recalled", "not_recalled は配列で書く")
            names = []
        seen: set[str] = set()
        for name in names:
            if (
                staged
                and isinstance(name, str)
                and (_LAYER_KEY_RE.match(name) or _ANGLE_KEY_RE.match(name))
            ):
                if name in seen:
                    result.add_error("not_recalled", f"名前が重複している: {name}")
                elif _check_deep_key(document, name, result):
                    seen.add(name)
            elif name not in NULLABLE_FIELDS:
                form = (
                    "null を許すフィールドの名前か、actions[0].basis、angles.others の形で書く"
                    if staged
                    else "null を許すフィールドの名前で書く"
                )
                result.add_error("not_recalled", f"{form}: {name}")
            elif name in seen:
                result.add_error("not_recalled", f"名前が重複している: {name}")
            elif name in present and document[name] is not None:
                result.add_error(
                    "not_recalled", f"{name} は not_recalled にあるので null で書く"
                )
            else:
                seen.add(name)
        rounds = _check_deep_dive(document, result) if staged else None
        for key in nulls:
            if key in seen:
                continue
            if staged and key in DEEP_FIELDS:
                # 深掘りで尋ねる項目は、そのまとまりを終えたと書いてあるときだけ WARN とする。
                done = next(
                    name for name, fields in ROUND_FIELDS.items() if key in fields
                )
                if rounds is not None and done in rounds:
                    result.add_warning(
                        key,
                        f"{key} が null で、not_recalled にない。deep_dive.rounds に {done} があるので、深掘りでこの項目を尋ねる",
                    )
                continue
            result.add_warning(
                key,
                f"{key} が null で、not_recalled にない。聞き取りでこの項目を尋ねる",
            )
        if staged and rounds:
            _check_rounds(document, rounds, seen, result)
    elif staged:
        _check_deep_dive(document, result)

    if version in DOCUMENT_VERSIONS:
        _check_v12_fields(document, result)
    return strings


def _check_deep_key(document: dict, name: str, result: ValidationResult) -> bool:
    """schema 1.3 の not_recalled にある行動の層と別の観点の名前を検査する。正しければ True を返す。"""
    layer = _LAYER_KEY_RE.match(name)
    if layer:
        actions = document.get("actions")
        index = int(layer.group(1))
        if (
            not isinstance(actions, list)
            or index >= len(actions)
            or not isinstance(actions[index], dict)
        ):
            result.add_error("not_recalled", f"{name} が指す行動がない")
            return False
        if actions[index].get(layer.group(2)) is not None:
            result.add_error(
                "not_recalled", f"{name} は not_recalled にあるので null で書く"
            )
            return False
        return True
    angle = _ANGLE_KEY_RE.match(name).group(1)
    if _angle_answers(document).get(angle) is not None:
        result.add_error(
            "not_recalled",
            f"{name} は not_recalled にあるので、answer を null で書くか要素を省く",
        )
        return False
    return True


def _angle_answers(document: dict) -> dict[str, Any]:
    """別の観点の名前から answer への対応を返す。形の誤りは _check_angles が報告する。"""
    answers: dict[str, Any] = {}
    angles = document.get("angles")
    for item in angles if isinstance(angles, list) else []:
        if isinstance(item, dict) and isinstance(item.get("angle"), str):
            answers.setdefault(item["angle"], item.get("answer"))
    return answers


def _check_deep_dive(document: dict, result: ValidationResult) -> list[str] | None:
    """schema 1.3 の deep_dive を検査し、終えたまとまりの名前を返す。深掘りの前（null）と誤りのときは None を返す。"""
    if "deep_dive" not in document:
        result.add_error("deep_dive", "deep_dive は必須である")
        return None
    deep_dive = document["deep_dive"]
    if deep_dive is None:
        return None
    if not isinstance(deep_dive, dict):
        result.add_error("deep_dive", "deep_dive はオブジェクトか null で書く")
        return None
    for key in ("focus", "rounds", "updated_at"):
        if key not in deep_dive:
            result.add_error(f"deep_dive.{key}", f"{key} は必須である")
    actions = document.get("actions")
    count = len(actions) if isinstance(actions, list) else 0
    focus = deep_dive.get("focus")
    focus_ok = focus is None or (
        isinstance(focus, int) and not isinstance(focus, bool) and 0 <= focus < count
    )
    if "focus" in deep_dive and not focus_ok:
        result.add_error(
            "deep_dive.focus",
            "focus は actions の要素の番号（0 から数える）か null で書く",
        )
    if "updated_at" in deep_dive and not is_date(deep_dive["updated_at"]):
        result.add_error(
            "deep_dive.updated_at", "updated_at は YYYY-MM-DD の実在する日付で書く"
        )
    rounds = deep_dive.get("rounds")
    if "rounds" not in deep_dive:
        return None
    if not isinstance(rounds, list):
        result.add_error("deep_dive.rounds", "rounds は配列で書く")
        return None
    done: list[str] = []
    for name in rounds:
        if name not in ROUNDS:
            result.add_error(
                "deep_dive.rounds",
                f"rounds は {', '.join(ROUNDS)} のいずれかで書く: {name}",
            )
        elif name in done:
            result.add_error("deep_dive.rounds", f"名前が重複している: {name}")
        else:
            done.append(name)
    if "focus" in done and focus_ok and focus is None:
        result.add_error(
            "deep_dive.focus",
            "rounds に focus があるので、focus に結果を左右した行動の番号を書く",
        )
    return done


def _check_rounds(
    document: dict, rounds: list[str], listed: set[str], result: ValidationResult
) -> None:
    """終えたと書いてあるまとまりの、行動の層と別の観点に、まだ尋ねていない項目がないかを調べる。"""
    actions = document.get("actions")
    actions = actions if isinstance(actions, list) else []
    deep_dive = document.get("deep_dive")
    focus = deep_dive.get("focus") if isinstance(deep_dive, dict) else None
    if (
        not isinstance(focus, int)
        or isinstance(focus, bool)
        or not 0 <= focus < len(actions)
    ):
        focus = None
    open_keys: list[tuple[str, str]] = []
    for index, action in enumerate(actions):
        if not isinstance(action, dict):
            continue
        if index == focus:
            done, layers = "focus", FOCUS_LAYERS
        else:
            done, layers = "actions", OTHER_ACTION_LAYERS
        if done in rounds:
            open_keys += [
                (done, f"actions[{index}].{name}")
                for name in layers
                if action.get(name) is None
            ]
    answers = _angle_answers(document)
    for done, angles in ROUND_ANGLES.items():
        if done in rounds:
            open_keys += [
                (done, f"angles.{name}") for name in angles if answers.get(name) is None
            ]
    for done, key in open_keys:
        if key not in listed:
            result.add_warning(
                key,
                f"{key} が null で、not_recalled にない。deep_dive.rounds に {done} があるので、深掘りでこの項目を尋ねる",
            )


def _check_v12_fields(document: dict, result: ValidationResult) -> None:
    """バージョン 1.2 で加わった career_entry と from_document を検査する。"""
    for key in ("career_entry", "from_document"):
        if key not in document:
            result.add_error(key, f"{key} は必須である")
    if "career_entry" in document:
        entry = document["career_entry"]
        if entry is not None and (
            not isinstance(entry, str) or not _ENTRY_ID_RE.fullmatch(entry)
        ):
            result.add_error(
                "career_entry", "career_entry は c と 2 桁の数字か null で書く"
            )
    if "from_document" not in document:
        return
    names = document["from_document"]
    if not isinstance(names, list):
        result.add_error("from_document", "from_document は配列で書く")
        return
    seen: set[str] = set()
    for name in names:
        if name not in NULLABLE_FIELDS:
            result.add_error(
                "from_document", f"null を許すフィールドの名前で書く: {name}"
            )
        elif name in seen:
            result.add_error("from_document", f"名前が重複している: {name}")
        elif not _is_nonempty_str(document.get(name)):
            result.add_error(
                "from_document", f"{name} は from_document にあるので文字列で書く"
            )
        else:
            seen.add(name)


def _quotations(answers: str) -> list[tuple[int, str]]:
    """回答の引用の行を (行番号, 引用) で返す。

    引用の行は、NFKC で正規化した行が「> {書類名}: {引用}」の形のものである。「>」の後の空白はなくてよい。
    段落の中のどこにあってもよい。形に合わない「>」で始まる行は、利用者の回答の文として扱う。
    行番号は LF で数える。
    """
    found: list[tuple[int, str]] = []
    for number, line in enumerate(split_lines(answers), start=1):
        match = _QUOTE_LINE_RE.match(_normalize(line))
        if match:
            found.append((number, match.group(2).strip()))
    return found


def _check_quotations(
    answers: str, sources: Sequence[str], from_document: Any, result: ValidationResult
) -> None:
    """回答の引用が --source の書類にあるかを検査する。"""
    quotations = _quotations(answers)
    named = isinstance(from_document, list) and bool(from_document)
    if not quotations:
        if named:
            result.add_error(
                "from_document", "from_document に名前があるが、回答に引用の行がない"
            )
        return
    if not sources:
        result.add_error(
            "--source", "回答に引用の行があるので、--source で書類を指定する"
        )
        return
    for number, quote in quotations:
        if not any(quote_in_source(quote, text) for text in sources):
            result.add_error(
                f"{number} 行目", f"引用が --source のどの書類にもない: {quote}"
            )


def _missing_items(text: str, answers: Source) -> Iterator[Any]:
    """text の各行から読み取った項目のうち、回答にないものを、同じ項目を 1 回ずつ返す。"""
    seen: set[str] = set()
    for line in _normalize(text).splitlines():
        for item in extract(line):
            key = item.text.casefold()
            if key not in seen and not answers.has(item):
                seen.add(key)
                yield item


def _lines(notes: str) -> list[str]:
    """メモを LF で行に分ける。行番号は、ファイルを LF で数えた行の番号と同じである。"""
    return notes.split("\n")


def _is_heading(line: str) -> bool:
    return line.strip().startswith("## ")


def _notes_lines(notes: str) -> list[str]:
    """回答と比べるメモの行を返す。行番号はファイルと同じである。

    見出しの行と、最初の見出しより前にある最初の評価基準の行は空にし、表題は「# 」を除く。
    """
    lines: list[str] = []
    title_done = criterion_done = in_body = False
    for line in _lines(notes):
        stripped = line.strip()
        if not title_done and stripped:
            title_done = True
            if stripped.startswith("# "):
                lines.append(stripped[2:])
                continue
        if _is_heading(line):
            in_body = True
            lines.append("")
        elif (
            not in_body
            and not criterion_done
            and _normalize(stripped).startswith(CRITERION_PREFIX)
        ):
            criterion_done = True
            lines.append("")
        else:
            lines.append(line)
    return lines


def _squeeze(text: str) -> str:
    """_spaced の結果から空白も除く。"""
    return _spaced(text).replace(" ", "")


def _spaced(text: str) -> str:
    """NFKC で正規化して大文字と小文字をそろえ、数字の桁区切りのコンマを除く。

    空白、幅のない文字、強調の記号は、続く分をまとめて 1 つの空白にする。
    """
    text = re.sub(r"[\s​-‍⁠﻿*_~`]+", " ", _normalize(text).casefold()).strip()
    return re.sub(r"(?<=[0-9]) ?, ?(?=[0-9] ?[0-9] ?[0-9])", "", text)


def _figure(item: str) -> Item | None:
    """社外で話せない項目が数値 1 つだけでできていれば、その数値を返す。"""
    found = extract(_normalize(item))
    if (
        len(found) == 1
        and found[0].kind == "数値"
        and _squeeze(found[0].text) == _squeeze(item)
    ):
        return found[0]
    return None


def _text_pattern(item: str) -> re.Pattern[str]:
    """数値以外の社外で話せない項目を、_spaced の結果から探す正規表現。

    数字で始まる項目と終わる項目は、前後の数字と続けて読まない。英字か数字で始まる項目と終わる項目は、
    空白を挟まずに隣り合う英字と数字があれば、長い言葉の一部として読み飛ばす。
    """
    squeezed = _squeeze(item)
    first, last = squeezed[0], squeezed[-1]
    before = r"(?<![0-9.])" if first.isdigit() else ""
    if first.isascii() and first.isalnum():
        before += r"(?<![a-z0-9])"
    after = r"(?![a-z0-9])" if last.isascii() and last.isalnum() else ""
    return re.compile(before + " ?".join(map(re.escape, squeezed)) + after)


def _confidential_line(item: str, lines: list[str]) -> int | None:
    """社外で話せない項目が最初に現れる行の番号を返す。見出しの行は読まない。

    数値の項目は、回答との比較と同じく値と助数詞で比べ、どちらかに助数詞がなければ値だけで比べる。
    ほかの項目は文字列で探す。どちらも、次の行へ折り返された項目を見つける。
    """
    # 正規化すると何も残らない項目は、どの行にも一致するので探さない。
    if not _squeeze(item):
        return None
    figure = _figure(item)
    pattern = None if figure else _text_pattern(item)

    def holds(text: str) -> bool:
        if not figure:
            return pattern.search(_spaced(text)) is not None
        return any(
            found.kind == "数値"
            and found.value == figure.value
            and (found.unit == figure.unit or not found.unit or not figure.unit)
            for found in extract(_normalize(text))
        )

    body = ["" if _is_heading(line) else line for line in lines]
    for number, line in enumerate(body, start=1):
        if holds(line):
            return number
        if (
            number < len(body)
            and holds(line.rstrip() + body[number].lstrip())
            and not holds(body[number])
        ):
            return number
    return None


def _first_out_of_order(order: list[tuple[str, int]]) -> int | None:
    """見出しの順序が正しければ None を返す。誤りがあれば順序を外れた最初の見出しの行番号を返し、
    必須の見出しが足りないときは 0 を返す。

    正しい順序は、必須の 4 つの見出しがこの順に並び、その後に任意の見出しが固定の順で 0 個以上続くものである。
    """
    if not set(_REQUIRED_HEADINGS) <= {name for name, _ in order}:
        return 0
    for i, (name, number) in enumerate(order[: len(_REQUIRED_HEADINGS)]):
        if name != _REQUIRED_HEADINGS[i]:
            return number
    last = -1
    for name, number in order[len(_REQUIRED_HEADINGS) :]:
        index = _OPTIONAL_HEADINGS.index(name) if name in _OPTIONAL_HEADINGS else -1
        if index <= last:
            return number
        last = index
    return None


def _check_notes_form(notes: str, result: ValidationResult) -> None:
    lines = _lines(notes)
    first = next(
        ((i, line) for i, line in enumerate(lines, start=1) if line.strip()), None
    )
    if first is None:
        result.add_error("--notes", "メモが空である")
        return
    if not _TITLE_RE.match(first[1]):
        result.add_error(f"{first[0]} 行目", "メモの最初の行は「# {見出し}」の形で書く")

    known = {_normalize(h): h for h in NOTE_HEADINGS}
    order: list[tuple[str, int]] = []
    counts: dict[str, int] = {}
    current: str | None = None
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if _is_heading(line):
            name = known.get(_normalize(stripped[3:].strip()))
            if name is None:
                result.add_error(
                    f"{number} 行目",
                    f"見出し「{stripped[3:].strip()}」は固定の見出しにない",
                )
            else:
                order.append((name, number))
                counts.setdefault(name, 0)
            current = name
        elif current is not None and stripped:
            counts[current] += 1
    wrong = _first_out_of_order(order)
    if wrong is not None:
        result.add_error(
            f"{wrong} 行目" if wrong else "--notes",
            f"見出しは {'、'.join(_REQUIRED_HEADINGS)} の順に書き、"
            f"{'、'.join(_OPTIONAL_HEADINGS)} を書く場合はその後にこの順で続ける",
        )
    warned: set[str] = set()
    for name, number in order:
        if name in _REQUIRED_HEADINGS and counts.get(name) == 0 and name not in warned:
            warned.add(name)
            result.add_warning(f"{number} 行目", f"見出し「{name}」の下に行がない")


def _check_notes(
    notes: str,
    answers: Source,
    targets: Sequence[str],
    confidential: list[str],
    result: ValidationResult,
) -> None:
    _check_notes_form(notes, result)
    # 資料ごとに分けて持ち、資料の末尾と次の資料の先頭を 1 つの言葉として読まない。
    held = [Source(text) for text in targets]
    seen: set[str] = set()
    for number, line in enumerate(_notes_lines(notes), start=1):
        for item in extract(_normalize(line)):
            key = item.text.casefold()
            if key in seen or answers.has(item):
                continue
            seen.add(key)
            path = f"{number} 行目"
            if item.kind != "数値" and any(target.has(item) for target in held):
                result.add_warning(
                    path,
                    f"{item.kind}「{item.text}」は応募先の資料にだけある。応募先について書く行で使う",
                )
            else:
                result.add_error(
                    path, f"{item.kind}「{item.text}」は回答に書かれていない"
                )

    lines = _lines(notes)
    for item in confidential:
        number = _confidential_line(item, lines)
        if number is not None:
            result.add_error(
                f"{number} 行目",
                f"「{item}」は社外で話せない項目である。代わりの言い方で書く",
            )


def validate(
    document: Any,
    answers: str,
    stem: str | None = None,
    notes: str | None = None,
    targets: Sequence[str] = (),
    sources: Sequence[str] = (),
) -> ValidationResult:
    """エピソードの記録を回答に照らして検査する。notes を渡すと、メモも検査する。

    stem は記録のファイル名から .json を除いたもので、None のときは episode_id との比較を省く。
    sources は回答の引用の照合先にする書類の本文で、回答に引用の行があるときに必要である。
    """
    result = ValidationResult()
    if not isinstance(document, dict):
        result.add_error("$", "ルートはオブジェクトで書く")
        return result
    if not answers.strip():
        result.add_error("--answers", "回答のファイルが空である")
        return result
    source = Source(answers)
    from_document = (
        document.get("from_document")
        if _rules_version(document) in DOCUMENT_VERSIONS
        else None
    )
    _check_quotations(answers, sources, from_document, result)
    for path, text in _check_record(document, stem, result):
        for item in _missing_items(text, source):
            result.add_error(path, f"{item.kind}「{item.text}」は回答に書かれていない")
    if notes is not None:
        raw = document.get("confidential")
        confidential = [
            c["item"]
            for c in (raw if isinstance(raw, list) else [])
            if isinstance(c, dict) and _is_nonempty_str(c.get("item"))
        ]
        _check_notes(notes, source, targets, confidential, result)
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
        description="エピソードの記録を、利用者の回答に照らして検証する。--notes でメモも検証する"
    )
    parser.add_argument("path", help="エピソードの記録 episodes/{エピソード ID}.json")
    parser.add_argument(
        "--answers",
        required=True,
        help="回答のファイル episodes/{エピソード ID}.answers.md",
    )
    parser.add_argument(
        "--source",
        action="append",
        default=[],
        help="回答の引用の行と比べる書類。career/sources/ の .md ファイルで、以前の版を含む。回答に引用の行があるとき指定し、複数回指定できる",
    )
    parser.add_argument(
        "--notes", help="求人ごとのメモ talks/{求人 ID}/{NN}-{エピソード ID}.md"
    )
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="応募先の資料（posting-check.json、report.md）。--notes と使い、複数回指定できる",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    result = ValidationResult()
    if args.target and not args.notes:
        result.add_error("--target", "--target は --notes と一緒に指定する")
    else:
        try:
            document = json.loads(load_text(args.path))
        except (OSError, ValueError) as e:
            result.add_error("$", f"記録を JSON として読めない: {e}")
        else:
            try:
                answers = load_text(args.answers)
                notes = load_text(args.notes) if args.notes else None
                targets = [load_target(p) for p in args.target]
                sources = [load_text(p) for p in args.source]
            except (OSError, ValueError) as e:
                result.add_error("$", f"ファイルを読めない: {e}")
            else:
                stem = os.path.splitext(os.path.basename(args.path))[0]
                result = validate(document, answers, stem, notes, targets, sources)
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(format_report(result, args.path))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
