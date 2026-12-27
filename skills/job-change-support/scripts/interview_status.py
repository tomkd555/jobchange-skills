"""job-change-support: 面接の回答の準備の進み具合（メモ、記録、台本）を一覧にする機械的な（非LLM）ツール。

標準ライブラリのみで、interview/ にある範囲ごとのフォルダー（common と求人 ID）を読み、次のことを示す。
評価はしない。示すのはファイルにある状態だけである。

- 質問ごとの、メモ、記録、台本の有無と、まだ要点のない必須の要素、音読の記録
- 範囲ごとの、転職理由、志望理由、将来ビジョンのつながりの記録（story.json）
- メモだけがあり、記録がまだない質問（作成中）
- 定番の質問（辞書で Core が yes の質問）のうち、台本がまだないもの

--checklist を付けると、1 つの範囲について最終チェックリストを出力する。辞書の最終チェックリストの項目ごとに
回答を探し、台本、音読の記録、自分で確かめた点、つながりの記録、企業への質問の数、模擬面接の回数と、
残っている項目を示す。回答は、指定した範囲のフォルダー、common の順に探す。

仕様の原本は references/interview-script-format.md、質問と回答の型は references/interview-question-templates.md である。

CLI:
    python interview_status.py <interview ディレクトリ> [--json]
    python interview_status.py <interview ディレクトリ> --checklist <範囲> [--talks <talks ディレクトリ>] [--json]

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

from field_catalog import is_date
from interview_catalog import Catalog, load_catalog  # noqa: E402
from validate_document import load_text  # noqa: E402
from validate_script import COMMON_SCOPE, open_elements  # noqa: E402
from validate_story import (  # noqa: E402
    LINK_LABELS,
    LINKS,
    STATE_LABELS,
    STATES,
    STORY_FILE,
    validate_file,
)

# 企業への質問として用意する数と、数える要素。根拠は references/interview-question-templates.md の
# 確かめる点 few_questions にある。
MIN_QUESTIONS = 5
QUESTIONS_TEMPLATE = "reverse_questions"
_QUESTION_KEY_RE = re.compile(r"^(?:question_[0-9]+|reserve)$")

_ID = r"(S[0-9]{3}|Q[0-9]{2}|X[0-9]{2})"
_MEMO_RE = re.compile(rf"^{_ID}\.memo\.md$")
_RECORD_RE = re.compile(rf"^{_ID}\.json$")
_SCRIPT_RE = re.compile(rf"^{_ID}\.md$")
_POSTING_ID_RE = re.compile(r"^.+-[0-9]{8}-[0-9]{2}$")


def _is_answer_data(name: str) -> bool:
    """回答のファイルと同じ拡張子で、つながりの記録でないファイルかを返す。"""
    return name.lower().endswith((".json", ".md")) and name != STORY_FILE


def _read_scope(
    directory: str, scope: str, catalog: Catalog, problems: list[str]
) -> list[dict]:
    rows: dict[str, dict[str, Any]] = {}

    def row(question_id: str) -> dict[str, Any]:
        return rows.setdefault(
            question_id,
            {
                "question_id": question_id,
                "scope": scope,
                "question": None,
                "template": None,
                "memo": False,
                "record": False,
                "script": False,
                "open": [],
                "left_out": [],
                "updated_at": None,
                "seconds": None,
                "read_aloud": None,
                "read_aloud_broken": False,
                "question_count": None,
            },
        )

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
            if _is_answer_data(name):
                problems.append(f"{scope}/{name}: 回答のファイル名の形でない")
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
        entry["question"] = (
            document.get("question")
            if isinstance(document.get("question"), str)
            else None
        )
        entry["template"] = (
            document.get("template")
            if isinstance(document.get("template"), str)
            else None
        )
        entry["updated_at"] = (
            document.get("updated_at")
            if isinstance(document.get("updated_at"), str)
            else None
        )
        left_out = document.get("left_out")
        entry["left_out"] = (
            [k for k in left_out if isinstance(k, str)]
            if isinstance(left_out, list)
            else []
        )
        entry["seconds"] = (
            document.get("seconds")
            if isinstance(document.get("seconds"), int)
            else None
        )
        value = document.get("read_aloud")
        entry["read_aloud"] = _read_aloud(value)
        if value is not None and entry["read_aloud"] is None:
            entry["read_aloud_broken"] = True
            field = "read_aloud.date" if isinstance(value, dict) else "read_aloud"
            problems.append(f"{scope}/{name}: {field} の形が違う")
        if entry["template"] == QUESTIONS_TEMPLATE:
            entry["question_count"] = _question_count(document.get("elements"))
        template = catalog.templates.get(entry["template"] or "")
        if template is None:
            problems.append(
                f"{scope}/{name}: 型「{document.get('template')}」は辞書にない"
            )
        else:
            entry["open"] = [
                template.element(k).label for k in open_elements(document, template)
            ]
    for entry in rows.values():
        question = catalog.questions.get(entry["question_id"])
        if entry["question"] is None and question is not None:
            entry["question"] = question.wording
        if entry["template"] is None and question is not None:
            entry["template"] = question.template
    return [rows[k] for k in sorted(rows)]


def _read_aloud(value: Any) -> dict | None:
    """記録の read_aloud から、日付、計った秒数、自分で確かめた点のキーを取り出す。形が違う値は None とする。"""
    if not isinstance(value, dict) or not is_date(value.get("date")):
        return None
    seconds = value.get("seconds")
    confirmed = value.get("confirmed")
    return {
        "date": value["date"],
        "seconds": seconds
        if isinstance(seconds, int) and not isinstance(seconds, bool)
        else None,
        "confirmed": [k for k in confirmed if isinstance(k, str)]
        if isinstance(confirmed, list)
        else [],
    }


def _question_count(elements: Any) -> int:
    """企業への質問の記録から、用意した質問の数を返す。"""
    count = 0
    for item in elements if isinstance(elements, list) else []:
        if (
            isinstance(item, dict)
            and isinstance(item.get("key"), str)
            and _QUESTION_KEY_RE.match(item["key"])
        ):
            count += len(item["points"]) if isinstance(item.get("points"), list) else 0
    return count


def _read_story(directory: str, scope: str) -> dict | None:
    """範囲のフォルダーにあるつながりの記録を読む。ファイルがなければ None を返す。"""
    path = os.path.join(directory, scope, STORY_FILE)
    if not os.path.isfile(path):
        return None
    document, result = validate_file(path)
    links = document.get("links") if isinstance(document, dict) else None
    keys = (
        [link.get("key") if isinstance(link, dict) else None for link in links]
        if isinstance(links, list)
        else None
    )
    if keys != list(LINKS) or any(link.get("state") not in STATES for link in links):
        links = []
    return {
        "links": [
            {
                "key": link["key"],
                "label": LINK_LABELS[link["key"]],
                "state": link["state"],
                "state_label": STATE_LABELS[link["state"]],
            }
            for link in links
        ],
        "errors": list(result.errors),
        "warnings": list(result.warnings),
        # answers の WARN は、つながりを確かめたあとに回答が変わったことを示す。
        "changed": any(w.startswith("[WARN] answers.") for w in result.warnings),
    }


def status(directory: str, catalog: Catalog | None = None) -> dict:
    """interview/ を読み、範囲ごとの質問の状態と、台本のない定番の質問を返す。"""
    catalog = catalog or load_catalog()
    scopes: list[dict] = []
    problems: list[str] = []
    if os.path.exists(directory):
        for name in sorted(os.listdir(directory)):
            if os.path.isfile(os.path.join(directory, name)) and _is_answer_data(name):
                problems.append(f"{name}: 範囲のフォルダーの外にある")
        names = sorted(
            n
            for n in os.listdir(directory)
            if os.path.isdir(os.path.join(directory, n))
        )
        names.sort(key=lambda n: n != COMMON_SCOPE)  # common を先頭にする
        for name in names:
            if name != COMMON_SCOPE and not _POSTING_ID_RE.match(name):
                problems.append(
                    f"{name}/: フォルダー名が {COMMON_SCOPE} でも求人 ID でもない"
                )
                continue
            scopes.append(
                {
                    "scope": name,
                    "questions": _read_scope(
                        os.path.join(directory, name), name, catalog, problems
                    ),
                    "story": _read_story(directory, name),
                }
            )

    scripted: dict[str, set[str]] = {
        s["scope"]: {q["question_id"] for q in s["questions"] if q["script"]}
        for s in scopes
    }
    postings = [s["scope"] for s in scopes if s["scope"] != COMMON_SCOPE]
    missing_common: list[dict] = []
    missing_posting: list[dict] = []
    for question in catalog.core_questions():
        item = {
            "question_id": question.question_id,
            "question": question.wording,
            "template": question.template,
        }
        if question.scope == COMMON_SCOPE:
            # 共通の質問は、共通の台本か、どれかの応募先向けの台本があれば準備済みとする。
            if not any(question.question_id in ids for ids in scripted.values()):
                missing_common.append(item)
        else:
            lacking = [
                p
                for p in postings
                if question.question_id not in scripted.get(p, set())
            ]
            drafted = question.question_id in scripted.get(COMMON_SCOPE, set())
            if lacking or (not postings and not drafted):
                missing_posting.append({**item, "postings": lacking})
    return {
        "directory": directory,
        "scopes": scopes,
        "drafting": [
            {"scope": s["scope"], "question_id": q["question_id"]}
            for s in scopes
            for q in s["questions"]
            if q["memo"] and not q["record"]
        ],
        "core_without_script": {"common": missing_common, "posting": missing_posting},
        "problems": problems,
    }


def _find_answer(
    question_ids: tuple[str, ...], folders: list[str], rows: dict[str, dict[str, dict]]
) -> dict | None:
    """項目の回答を探す。台本のある回答を先に、質問の順、フォルダーの順で探す。"""
    candidates = [
        rows[f][q] for q in question_ids for f in folders if q in rows.get(f, {})
    ]
    return next(
        (c for c in candidates if c["script"]), candidates[0] if candidates else None
    )


def checklist(
    directory: str, scope: str, talks: str | None = None, catalog: Catalog | None = None
) -> dict:
    """1 つの範囲の最終チェックリストを返す。talks を渡すと、模擬面接の記録も数える。"""
    catalog = catalog or load_catalog()
    if not catalog.checklist:
        raise ValueError(f"{catalog.path}: 最終チェックリストの表が見つからない")
    if scope != COMMON_SCOPE and not _POSTING_ID_RE.match(scope):
        raise ValueError(f"範囲は {COMMON_SCOPE} か求人 ID で指定する: {scope}")
    report = status(directory, catalog)
    rows = {
        s["scope"]: {q["question_id"]: q for q in s["questions"]}
        for s in report["scopes"]
    }
    folders = [scope] if scope == COMMON_SCOPE else [scope, COMMON_SCOPE]

    items: list[dict] = []
    remaining: list[dict] = []
    question_count: int | None = None

    def left(code: str, item: str, text: str) -> None:
        remaining.append({"code": code, "item": item, "text": f"{item}: {text}"})

    for item in catalog.checklist:
        answer = _find_answer(item.question_ids, folders, rows)
        question_id = answer["question_id"] if answer else item.question_ids[0]
        name = f"{item.label}（{question_id}）"
        template = catalog.templates.get(
            (answer or {}).get("template") or catalog.questions[question_id].template
        )
        self_checks = catalog.self_checks_for(template.template_id) if template else ()
        read = answer["read_aloud"] if answer else None
        confirmed = set(read["confirmed"]) if read else set()
        entry = {
            "item": item.label,
            "question_id": question_id,
            "scope": answer["scope"] if answer else None,
            "script": bool(answer and answer["script"]),
            "open": answer["open"] if answer else [],
            "seconds": answer["seconds"] if answer else None,
            "limit": template.limit if template else None,
            "read_aloud": read,
            "changed_after_read": bool(
                read and answer["updated_at"] and answer["updated_at"] > read["date"]
            ),
            "self_checks": {
                "confirmed": sum(1 for c in self_checks if c.key in confirmed),
                "total": len(self_checks),
                "open": [c.text for c in self_checks if c.key not in confirmed],
            },
        }
        items.append(entry)
        if answer and answer["question_count"] is not None:
            question_count = answer["question_count"]
        if not entry["script"]:
            left("no_script", name, "台本がない")
            continue
        if entry["open"]:
            left(
                "open_element",
                name,
                f"必須の要素「{'、'.join(entry['open'])}」の要点がない",
            )
        if read is None:
            if not answer["read_aloud_broken"]:
                left("not_read", name, "音読の記録がない")
            continue
        if entry["changed_after_read"]:
            left("changed_after_read", name, "音読のあとに回答が変わった")
        if (
            read["seconds"] is not None
            and entry["limit"] is not None
            and read["seconds"] > entry["limit"]
        ):
            left(
                "over_limit",
                name,
                f"計った時間 {read['seconds']} 秒が上限の {entry['limit']} 秒を超えている",
            )
        if entry["self_checks"]["open"]:
            left(
                "self_checks_open",
                name,
                f"自分で確かめる点が {len(entry['self_checks']['open'])} 件残っている",
            )

    story = _read_story(directory, scope)
    if story is None:
        left("no_story", "一貫性", "つながりの記録がない")
    elif story["errors"]:
        left(
            "story_error",
            "一貫性",
            f"つながりの記録に ERROR が {len(story['errors'])} 件ある",
        )
    else:
        for link in story["links"]:
            if link["state"] == "open":
                left("link_open", "一貫性", f"「{link['label']}」の確認が残っている")
        if story["changed"]:
            left("story_changed", "一貫性", "つながりを確かめたあとに回答が変わった")

    if question_count is not None and question_count < MIN_QUESTIONS:
        left(
            "few_questions",
            "企業への質問",
            f"質問が {question_count} 個ある。{MIN_QUESTIONS} 個以上を用意する",
        )

    mock: dict | None = None
    if talks is not None and scope != COMMON_SCOPE:
        mock_dir = os.path.join(talks, scope, "mock")
        names = (
            sorted(
                (
                    n
                    for n in os.listdir(mock_dir)
                    if n.endswith(".md") and os.path.isfile(os.path.join(mock_dir, n))
                ),
                # 通し番号を数として比べる。
                key=lambda n: [
                    int(part) if i % 2 else part
                    for i, part in enumerate(re.split(r"([0-9]+)", n))
                ],
            )
            if os.path.isdir(mock_dir)
            else []
        )
        mock = {"count": len(names), "latest": names[-1] if names else None}
        if not names:
            left("no_mock", "模擬面接", "記録がない")

    return {
        "directory": directory,
        "scope": scope,
        "items": items,
        "story": story,
        "question_count": question_count,
        "min_questions": MIN_QUESTIONS,
        "mock": mock,
        "remaining": remaining,
        "problems": [
            p
            for p in report["problems"]
            if p.startswith(tuple(f"{f}/" for f in folders))
        ],
    }


def _mark(value: bool) -> str:
    return "あり" if value else "なし"


def _read_label(read: dict | None) -> str:
    if read is None:
        return ""
    return (
        read["date"]
        if read["seconds"] is None
        else f"{read['date']}（{read['seconds']} 秒）"
    )


def _problem_lines(problems: list[str]) -> list[str]:
    if not problems:
        return []
    return ["", "## 読み取れなかった項目", *(f"- {p}" for p in problems)]


def format_checklist(report: dict) -> str:
    label = "共通" if report["scope"] == COMMON_SCOPE else report["scope"]
    lines = [
        f"面接準備の最終チェックリスト: {label}",
        "",
        "## 回答",
        "",
        "| 項目 | 質問 | 範囲 | 台本 | 要点のない必須の要素 | 音読 | 計った時間 | 自分で確かめた点 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for item in report["items"]:
        read = item["read_aloud"]
        measured = ""
        if read and read["seconds"] is not None:
            bounds = f"目安 {item['seconds']} 秒" + (
                f"、上限 {item['limit']} 秒" if item["limit"] is not None else ""
            )
            measured = f"{read['seconds']} 秒（{bounds}）"
        checks = (
            f"{item['self_checks']['confirmed']}/{item['self_checks']['total']}"
            if read
            else ""
        )
        lines.append(
            f"| {item['item']} | {item['question_id']} | {item['scope'] or ''} | {_mark(item['script'])} | "
            f"{'、'.join(item['open'])} | {read['date'] if read else ''} | {measured} | {checks} |"
        )
    lines += ["", "## 一貫性（転職理由、志望理由、将来ビジョン）"]
    story = report["story"]
    if story is None:
        lines.append("つながりの記録はまだない。")
    else:
        lines += [
            f"- {link['label']}: {link['state_label']}" for link in story["links"]
        ]
        lines += [f"- {message}" for message in story["errors"] + story["warnings"]]
    if report["question_count"] is not None:
        lines += [
            "",
            "## 企業への質問",
            f"- 用意した質問: {report['question_count']} 個（{report['min_questions']} 個以上を用意する）",
        ]
    if report["mock"] is not None:
        mock = report["mock"]
        lines += [
            "",
            "## 模擬面接",
            f"- {mock['count']} 回"
            + (f"（最新: {mock['latest']}）" if mock["latest"] else ""),
        ]
    lines += ["", f"## 残っている項目（{len(report['remaining'])} 件）"]
    lines += [f"- {r['text']}" for r in report["remaining"]] or [
        "残っている項目はない。"
    ]
    lines += _problem_lines(report["problems"])
    return "\n".join(lines)


def format_report(report: dict) -> str:
    lines = [f"面接の回答の一覧: {report['directory']}"]
    if not report["scopes"]:
        lines.append("回答のファイルはまだない。")
    for scope in report["scopes"]:
        label = "共通" if scope["scope"] == COMMON_SCOPE else scope["scope"]
        lines += [
            "",
            f"## {label}",
            "",
            "| 質問 | 質問の文 | 型 | メモ | 記録 | 台本 | 要点のない必須の要素 | 音読 | 更新日 |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for q in scope["questions"]:
            lines.append(
                f"| {q['question_id']} | {q['question'] or ''} | {q['template'] or ''} | {_mark(q['memo'])} | "
                f"{_mark(q['record'])} | {_mark(q['script'])} | {'、'.join(q['open'])} | {_read_label(q['read_aloud'])} | "
                f"{q['updated_at'] or ''} |"
            )
        story = scope["story"]
        if story is not None:
            links = "、".join(
                f"{link['label']}: {link['state_label']}" for link in story["links"]
            )
            lines += ["", f"つながりの記録: {links or '読み取れない'}"]
            lines += [f"- {message}" for message in story["errors"] + story["warnings"]]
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
    lines += _problem_lines(report["problems"])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(
        description="面接の回答の準備の進み具合を一覧にする"
    )
    parser.add_argument("directory", help="interview ディレクトリ")
    parser.add_argument(
        "--checklist",
        metavar="SCOPE",
        help="最終チェックリストを出力する範囲（common か求人 ID）",
    )
    parser.add_argument(
        "--talks",
        metavar="DIR",
        help="talks ディレクトリ。--checklist と使い、模擬面接の記録を数える",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    if args.talks and not args.checklist:
        parser.error("--talks は --checklist と一緒に指定する")
    try:
        if args.checklist is not None:
            report = checklist(args.directory, args.checklist, args.talks)
            text = format_checklist(report)
        else:
            report = status(args.directory)
            text = format_report(report)
    except (OSError, ValueError) as e:
        print(f"読めない: {e}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
