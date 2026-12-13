"""job-change-support: 面接の回答の準備の進み具合（メモ、記録、台本）を一覧にする機械的な（非LLM）ツール。

標準ライブラリのみで、interview/ にある範囲ごとのフォルダー（common と求人 ID）を読み、次のことを示す。
評価はしない。示すのはファイルにある状態だけである。

- 質問ごとの、メモ、記録、台本の有無と、まだ要点のない必須の要素
- メモだけがあり、記録がまだない質問（作成中）
- 定番の質問（辞書で Core が yes の質問）のうち、台本がまだないもの

仕様の原本は references/interview-script-format.md、質問と回答の型は references/interview-question-templates.md である。

CLI:
    python interview_status.py <interview ディレクトリ> [--json]

終了コード: 0 = 一覧を出力した（ディレクトリがまだないときは空の一覧）、2 = ディレクトリまたは辞書を読めない
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interview_catalog import Catalog, load_catalog  # noqa: E402
from validate_document import load_text  # noqa: E402
from validate_script import COMMON_SCOPE, open_elements  # noqa: E402

_ID = r"(S[0-9]{2,3}|Q[0-9]{2}|X[0-9]{2})"
_MEMO_RE = re.compile(rf"^{_ID}\.memo\.md$")
_RECORD_RE = re.compile(rf"^{_ID}\.json$")
_SCRIPT_RE = re.compile(rf"^{_ID}\.md$")
_POSTING_ID_RE = re.compile(r"^.+-[0-9]{8}-[0-9]{2}$")


def _read_scope(directory: str, scope: str, catalog: Catalog, problems: list[str]) -> list[dict]:
    rows: dict[str, dict[str, Any]] = {}

    def row(question_id: str) -> dict[str, Any]:
        return rows.setdefault(question_id, {
            "question_id": question_id, "scope": scope, "question": None, "template": None,
            "memo": False, "record": False, "script": False, "open": [], "left_out": [], "updated_at": None,
        })

    for name in sorted(os.listdir(directory)):
        path = os.path.join(directory, name)
        if not os.path.isfile(path):
            continue
        m = _MEMO_RE.match(name)
        if m:
            row(m.group(1))["memo"] = True
            continue
        m = _SCRIPT_RE.match(name)
        if m:
            row(m.group(1))["script"] = True
            continue
        m = _RECORD_RE.match(name)
        if not m:
            continue
        entry = row(m.group(1))
        try:
            document = json.loads(load_text(path))
        except (OSError, ValueError) as e:
            problems.append(f"{scope}/{name}: 記録を JSON として読めない（{e}）")
            continue
        if not isinstance(document, dict):
            problems.append(f"{scope}/{name}: ルートがオブジェクトでない")
            continue
        entry["record"] = True
        entry["question"] = document.get("question") if isinstance(document.get("question"), str) else None
        entry["template"] = document.get("template") if isinstance(document.get("template"), str) else None
        entry["updated_at"] = document.get("updated_at") if isinstance(document.get("updated_at"), str) else None
        left_out = document.get("left_out")
        entry["left_out"] = [k for k in left_out if isinstance(k, str)] if isinstance(left_out, list) else []
        template = catalog.templates.get(entry["template"] or "")
        if template is None:
            problems.append(f"{scope}/{name}: 型「{document.get('template')}」は辞書にない")
        else:
            entry["open"] = [template.element(k).label for k in open_elements(document, template)]
    for entry in rows.values():
        question = catalog.questions.get(entry["question_id"])
        if entry["question"] is None and question is not None:
            entry["question"] = question.wording
        if entry["template"] is None and question is not None:
            entry["template"] = question.template
    return [rows[k] for k in sorted(rows)]


def status(directory: str, catalog: Catalog | None = None) -> dict:
    """interview/ を読み、範囲ごとの質問の状態と、台本のない定番の質問を返す。"""
    catalog = catalog or load_catalog()
    scopes: list[dict] = []
    problems: list[str] = []
    if os.path.isdir(directory):
        names = sorted(n for n in os.listdir(directory) if os.path.isdir(os.path.join(directory, n)))
        names.sort(key=lambda n: n != COMMON_SCOPE)  # common を先頭にする
        for name in names:
            if name != COMMON_SCOPE and not _POSTING_ID_RE.match(name):
                problems.append(f"{name}/: フォルダー名が {COMMON_SCOPE} でも求人 ID でもない")
                continue
            scopes.append({"scope": name, "questions": _read_scope(os.path.join(directory, name), name, catalog, problems)})

    scripted: dict[str, set[str]] = {
        s["scope"]: {q["question_id"] for q in s["questions"] if q["script"]} for s in scopes
    }
    postings = [s["scope"] for s in scopes if s["scope"] != COMMON_SCOPE]
    missing_common: list[dict] = []
    missing_posting: list[dict] = []
    for question in catalog.core_questions():
        item = {"question_id": question.question_id, "question": question.wording, "template": question.template}
        if question.scope == COMMON_SCOPE:
            # 共通の質問は、共通の台本か、どれかの応募先向けの台本があれば準備済みとする。
            if not any(question.question_id in ids for ids in scripted.values()):
                missing_common.append(item)
        else:
            lacking = [p for p in postings if question.question_id not in scripted.get(p, set())]
            if lacking or not postings:
                missing_posting.append({**item, "postings": lacking})
    return {
        "directory": directory,
        "scopes": scopes,
        "drafting": [
            {"scope": s["scope"], "question_id": q["question_id"]}
            for s in scopes for q in s["questions"] if q["memo"] and not q["record"]
        ],
        "core_without_script": {"common": missing_common, "posting": missing_posting},
        "problems": problems,
    }


def _mark(value: bool) -> str:
    return "あり" if value else "なし"


def format_report(report: dict) -> str:
    lines = [f"面接の回答の一覧: {report['directory']}"]
    if not report["scopes"]:
        lines.append("回答のファイルはまだない。")
    for scope in report["scopes"]:
        label = "共通" if scope["scope"] == COMMON_SCOPE else scope["scope"]
        lines += ["", f"## {label}", "", "| 質問 | 質問の文 | 型 | メモ | 記録 | 台本 | 要点のない必須の要素 | 更新日 |", "|---|---|---|---|---|---|---|---|"]
        for q in scope["questions"]:
            lines.append(
                f"| {q['question_id']} | {q['question'] or ''} | {q['template'] or ''} | {_mark(q['memo'])} | "
                f"{_mark(q['record'])} | {_mark(q['script'])} | {'、'.join(q['open'])} | {q['updated_at'] or ''} |"
            )
    if report["drafting"]:
        lines += ["", "## 作成中（メモだけがある質問）"]
        lines += [f"- {d['scope']}/{d['question_id']}" for d in report["drafting"]]
    core = report["core_without_script"]
    if core["common"]:
        lines += ["", "## 台本のない定番の質問（共通）"]
        lines += [f"- {q['question_id']} {q['question']}" for q in core["common"]]
    if core["posting"]:
        lines += ["", "## 台本のない定番の質問（応募先ごと）"]
        for q in core["posting"]:
            where = f"（{'、'.join(q['postings'])}）" if q["postings"] else ""
            lines.append(f"- {q['question_id']} {q['question']}{where}")
    if report["problems"]:
        lines += ["", "## 読み取れなかった項目"]
        lines += [f"- {p}" for p in report["problems"]]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(description="面接の回答の準備の進み具合を一覧にする")
    parser.add_argument("directory", help="interview ディレクトリ")
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    try:
        report = status(args.directory)
    except (OSError, ValueError) as e:
        print(f"読めない: {e}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else format_report(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
