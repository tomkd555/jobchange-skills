"""job-change-support: 3 つの回答のつながりの記録（interview/{範囲}/story.json）の機械的な（非LLM）検証ツール。

標準ライブラリのみで、転職理由、志望理由、将来ビジョンの 3 つの回答のつながりの記録を検査する。
記録が指す回答の記録（interview/{範囲}/{質問 ID}.json）も読み、回答の型と更新日を確かめる。
仕様の原本は references/interview-script-format.md である。

CLI:
    python validate_story.py <story.json> [--json]

終了コード: 0 = PASS（ERROR 0件。WARN があっても PASS）、1 = FAIL（ERROR 1件以上）
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from field_catalog import is_date  # noqa: E402
from validate_company_index import ValidationResult  # noqa: E402
from validate_document import load_text  # noqa: E402

KNOWN_SCHEMA_VERSIONS = ("1.0",)
STORY_FILE = "story.json"
COMMON_SCOPE = "common"
# 回答の役割と、その役割に使える回答の型。
ROLES: dict[str, tuple[str, ...]] = {
    "leaving": ("leaving_reason",),
    "motivation": ("motivation",),
    "vision": ("career_plan", "after_joining"),
}
ROLE_LABELS = {
    "leaving": "転職理由",
    "motivation": "志望理由",
    "vision": "将来ビジョン",
}
# つながりのキー。この順に書く。
LINKS = ("leaving_to_motivation", "motivation_to_vision", "vision_to_leaving")
LINK_LABELS = {
    "leaving_to_motivation": "転職理由から志望理由",
    "motivation_to_vision": "志望理由から将来ビジョン",
    "vision_to_leaving": "将来ビジョンから転職理由",
}
STATES = ("connected", "supplemented", "open")
STATE_LABELS = {
    "connected": "つながる",
    "supplemented": "事情を補った",
    "open": "これから確かめる",
}

_POSTING_ID_RE = re.compile(r"^.+-[0-9]{8}-[0-9]{2}$")
_ANSWER_RE = re.compile(r"^(?P<scope>[^/]+)/(?P<id>S[0-9]{3}|Q[0-9]{2}|X[0-9]{2})$")


def _check_answers(
    document: dict, interview_dir: str | None, result: ValidationResult
) -> None:
    answers = document["answers"]
    if not isinstance(answers, dict) or set(answers) != set(ROLES):
        result.add_error(
            "answers",
            f"answers は {', '.join(ROLES)} の 3 つのキーを持つオブジェクトで書く",
        )
        return
    scope = document["scope"]
    for role, allowed in ROLES.items():
        path = f"answers.{role}"
        value = answers[role]
        m = _ANSWER_RE.match(value) if isinstance(value, str) else None
        if not m:
            result.add_error(path, f"{path} は「{{範囲}}/{{質問 ID}}」の形で書く")
            continue
        if m.group("scope") not in (COMMON_SCOPE, scope):
            result.add_error(
                path,
                f"回答「{value}」の範囲は {COMMON_SCOPE} か、この記録の scope で書く",
            )
            continue
        if interview_dir is None:
            continue
        record_path = os.path.join(
            interview_dir, m.group("scope"), m.group("id") + ".json"
        )
        try:
            record = json.loads(load_text(record_path))
        except (OSError, ValueError):
            result.add_error(path, f"回答の記録「{value}.json」を読めない")
            continue
        if not isinstance(record, dict) or record.get("template") not in allowed:
            result.add_error(
                path, f"{ROLE_LABELS[role]}の回答の型は {' か '.join(allowed)} である"
            )
            continue
        updated = record.get("updated_at")
        if (
            is_date(updated)
            and is_date(document["updated_at"])
            and updated > document["updated_at"]
        ):
            result.add_warning(
                path,
                f"つながりを確かめたあとに、{ROLE_LABELS[role]}の回答（{value}）が変わった",
            )


def _check_links(document: dict, result: ValidationResult) -> None:
    links = document["links"]
    keys = (
        [item.get("key") if isinstance(item, dict) else None for item in links]
        if isinstance(links, list)
        else None
    )
    if keys != list(LINKS):
        result.add_error(
            "links", f"links は {', '.join(LINKS)} を、この順に 1 つずつ書く"
        )
        return
    for i, item in enumerate(links):
        state = item.get("state")
        if state not in STATES:
            result.add_error(
                f"links[{i}].state", f"state は {'、'.join(STATES)} のいずれかで書く"
            )
        elif state == "open":
            result.add_warning(
                f"links[{i}].state",
                f"「{LINK_LABELS[item['key']]}」のつながりの確認が残っている",
            )


def validate(
    document: Any, scope_dir: str | None = None, interview_dir: str | None = None
) -> ValidationResult:
    """つながりの記録を検査する。

    scope_dir は記録のあるフォルダーの名前、interview_dir は interview ディレクトリである。
    None のときは、それぞれ scope との比較、回答の記録の確認を省く。
    """
    result = ValidationResult()
    if not isinstance(document, dict):
        result.add_error("$", "ルートはオブジェクトで書く")
        return result
    required = (
        "schema_version",
        "scope",
        "recorded_at",
        "updated_at",
        "answers",
        "links",
    )
    missing = [name for name in required if name not in document]
    for name in missing:
        result.add_error(name, f"{name} がない")
    if missing:
        return result

    if document["schema_version"] not in KNOWN_SCHEMA_VERSIONS:
        result.add_warning(
            "schema_version",
            f"schema_version「{document['schema_version']}」は知らない版である",
        )
    scope = document["scope"]
    if not isinstance(scope, str) or not (
        scope == COMMON_SCOPE or _POSTING_ID_RE.match(scope)
    ):
        result.add_error("scope", f"scope は {COMMON_SCOPE} か求人 ID で書く")
    elif scope_dir is not None and scope != scope_dir:
        result.add_error(
            "scope", f"scope「{scope}」がフォルダー名「{scope_dir}」と違う"
        )
    for name in ("recorded_at", "updated_at"):
        if not is_date(document[name]):
            result.add_error(name, f"{name} は YYYY-MM-DD の実在する日付で書く")
    _check_answers(document, interview_dir, result)
    _check_links(document, result)
    return result


def validate_file(path: str) -> tuple[Any, ValidationResult]:
    """story.json を読んで検査し、(読めた内容, 結果) を返す。読めないときの内容は None である。"""
    try:
        document = json.loads(load_text(path))
    except (OSError, ValueError) as e:
        result = ValidationResult()
        result.add_error("$", f"記録を JSON として読めない: {e}")
        return None, result
    scope_path = os.path.dirname(os.path.abspath(path))
    return document, validate(
        document, os.path.basename(scope_path), os.path.dirname(scope_path)
    )


def format_report(result: ValidationResult, path: str) -> str:
    lines = [f"検証対象: {path}"]
    lines += result.errors + result.warnings
    lines.append(
        f"結果: {'PASS' if result.ok else 'FAIL'}（ERROR {len(result.errors)} 件、WARN {len(result.warnings)} 件）"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(
        description="転職理由、志望理由、将来ビジョンのつながりの記録を検証する"
    )
    parser.add_argument("path", help="つながりの記録 interview/{範囲}/story.json")
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    _, result = validate_file(args.path)
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(format_report(result, args.path))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
