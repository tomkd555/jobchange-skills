"""job-change-support: エピソードの進み具合（候補、整理、深掘り）を一覧にする機械的な（非LLM）ツール。

標準ライブラリのみで、episodes/ にある記録（{エピソード ID}.json）、回答のファイル（{エピソード ID}.answers.md）、
候補の一覧（candidates.md）を読み、次のことを示す。評価はしない。示すのはファイルにある状態だけである。

- エピソードごとの段階（整理済み、深掘りのまとまりの数）と、まだ尋ねていない項目
- 回答のファイルだけがあり、記録がまだないエピソード（聞き取り中）
- 未記録の候補
- テーマごとの件数
- 経歴一覧の行別の、洗い出したやったことの件数、記録、未記録の候補（--map を付けたとき。エピソードのない行も示す）
- 仕事全体をまとめた記録（--map を付けたとき）。見出しが経歴一覧の行の名前と同じ記録と、
  行動のうち 2 件以上がその行の書類の文と同じ記録である

仕様の原本は references/episode-format.md である。まとまりと項目の対応は validate_episode.py と同じものを使う。

CLI:
    python episode_status.py <episodes ディレクトリ> [--map <career/map.json>] [--json]

終了コード: 0 = 一覧を出力した（ディレクトリがまだないときは空の一覧）、2 = ディレクトリを読めない
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import sys
import unicodedata
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validate_document import load_text  # noqa: E402
from validate_episode import (  # noqa: E402
    DOCUMENT_NAMES,
    FOCUS_LAYERS,
    KNOWN_SCHEMA_VERSIONS,
    NULLABLE_FIELDS,
    OTHER_ACTION_LAYERS,
    ROUND_ANGLES,
    ROUND_FIELDS,
    ROUNDS,
    STAGED_VERSIONS,
    THEMES,
)

CANDIDATES_FILE = "candidates.md"
# 整理と深掘りを 1 回の聞き取りで書いた版。
LEGACY_VERSIONS = tuple(v for v in KNOWN_SCHEMA_VERSIONS if v not in STAGED_VERSIONS)
DROPPED = "見送り"
WHOLE_JOB = "仕事全体をまとめた記録"
OWN_WORDS = "本人"
ORIGINS = (OWN_WORDS, *DOCUMENT_NAMES)
# 利用者が自分で書いた行の出典。
USER_ORIGINS = (OWN_WORDS, "メモ")
THEME_LABELS = {
    "success": "成功した仕事",
    "failure": "失敗から学んだ仕事",
    "hardest": "最も難しかった仕事",
    "requirement": "応募先の評価基準",
    "other": "その他",
    "work": "洗い出した仕事",
}
ROUND_LABELS = {
    "focus": "結果を左右した行動",
    "result": "結果の裏付け",
    "judgement": "判断と学び",
    "actions": "ほかの行動",
}
FIELD_LABELS = {
    "period": "時期",
    "situation": "状況",
    "role": "役割",
    "task": "目標",
    "success_measure": "達成の基準",
    "constraints": "制約",
    "result": "結果",
    "lesson": "学び",
}
ORGANIZE_FIELDS = tuple(
    name
    for name in NULLABLE_FIELDS
    if name not in ("success_measure", "constraints", "lesson")
)
_RECORD_RE = re.compile(r"^(e[0-9]{3})\.json$")
_ANSWERS_RE = re.compile(r"^(e[0-9]{3})\.answers\.md$")
_CANDIDATE_ID_RE = re.compile(r"^k[0-9]{2,}$")
# 先頭の「|」を欠いた候補の行。
_BARE_ROW_RE = re.compile(r"k[0-9]{2,}\s*\|")
_ENTRY_RE = re.compile(r"^c[0-9]{2}$")
_EPISODE_RE = re.compile(r"^e[0-9]{3}$")
_CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")


def read_candidates(text: str) -> tuple[list[dict], list[str]]:
    """候補の一覧の表を読み、(候補の配列, 読めなかった行の説明) を返す。

    表の行は「| k01 | c01 | 本人 | 利用者の書いた 1 行 | e001 |」の形である。経歴の欄は c と 2 桁の数字か「-」、
    出典の欄は「本人」か資料の名前（履歴書、職務経歴書、経歴の箇条書き、メモ）、
    エピソードの欄は e と 3 桁の数字か、空か、「見送り」である。「見送り」の候補は一覧に残り、
    未記録の候補には数えない。本文の「|」は「\\|」と書く。
    出典の欄がない 4 列の行（以前の形式）は、出典を「本人」として読む。
    4 列でも 3 列目が出典の値であれば、最後の欄が空の 5 列の行として読む。
    """
    candidates: list[dict] = []
    problems: list[str] = []
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        outside_form = f"{CANDIDATES_FILE} {number} 行目: 候補の行は「| k01 | c01 | 本人 | やったこと | e001 |」の形で書く"
        if not stripped.startswith("|"):
            if _BARE_ROW_RE.match(stripped):
                problems.append(outside_form)
            continue
        cells = [
            c.strip().replace("\\|", "|") for c in _CELL_SPLIT_RE.split(stripped)[1:]
        ]
        # 行末の「|」の後の空の要素は欄でない。
        if cells and not cells[-1] and stripped.endswith("|"):
            cells.pop()
        while len(cells) > 5 and not cells[-1]:
            cells.pop()
        if (
            not any(cells)
            or cells[0] == "No."
            or (cells[0] and set(cells[0]) <= set("-: "))
        ):
            continue
        if len(cells) == 4:
            if unicodedata.normalize("NFKC", cells[2]) in ORIGINS:
                cells.append("")
            else:
                cells.insert(2, OWN_WORDS)
        if len(cells) != 5 or not _CANDIDATE_ID_RE.fullmatch(cells[0]) or not cells[3]:
            problems.append(outside_form)
            continue
        entry = cells[1] if _ENTRY_RE.fullmatch(cells[1]) else None
        episode = cells[4] if _EPISODE_RE.fullmatch(cells[4]) else None
        if cells[1] not in ("", "-") and entry is None:
            problems.append(
                f"{CANDIDATES_FILE} {number} 行目: 経歴の欄は c と 2 桁の数字か「-」で書く"
            )
        origin = unicodedata.normalize("NFKC", cells[2])
        if origin not in ORIGINS:
            problems.append(
                f"{CANDIDATES_FILE} {number} 行目: 出典の欄は {'、'.join(ORIGINS)} のいずれかで書く"
            )
        dropped = cells[4] == DROPPED
        if cells[4] not in ("", "-", DROPPED) and episode is None:
            problems.append(
                f"{CANDIDATES_FILE} {number} 行目: エピソードの欄は e と 3 桁の数字か、空か、「{DROPPED}」で書く"
            )
        candidates.append(
            {
                "candidate_id": cells[0],
                "career_entry": entry,
                "origin": origin,
                "line": cells[3],
                "episode_id": episode,
                "dropped": dropped,
            }
        )
    return candidates, problems


def _angle_answers(document: dict) -> dict[str, Any]:
    answers: dict[str, Any] = {}
    angles = document.get("angles")
    for item in angles if isinstance(angles, list) else []:
        if isinstance(item, dict) and isinstance(item.get("angle"), str):
            answers.setdefault(item["angle"], item.get("answer"))
    return answers


def _open_keys(document: dict) -> dict[str, list[str]]:
    """schema 1.3 の記録で、まとまりごとに、まだ尋ねていない項目（null で not_recalled にないもの）を返す。"""
    listed = document.get("not_recalled")
    listed = (
        {name for name in listed if isinstance(name, str)}
        if isinstance(listed, list)
        else set()
    )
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
    found: dict[str, list[str]] = {name: [] for name in ROUNDS}
    for index, action in enumerate(actions):
        if not isinstance(action, dict):
            continue
        name, layers = (
            ("focus", FOCUS_LAYERS)
            if index == focus
            else ("actions", OTHER_ACTION_LAYERS)
        )
        found[name] += [
            f"actions[{index}].{layer}" for layer in layers if action.get(layer) is None
        ]
    answers = _angle_answers(document)
    for name, fields in ROUND_FIELDS.items():
        found[name] += [field for field in fields if document.get(field) is None]
    for name, angles in ROUND_ANGLES.items():
        found[name] += [
            f"angles.{angle}" for angle in angles if answers.get(angle) is None
        ]
    return {
        name: [key for key in keys if key not in listed] for name, keys in found.items()
    }


def describe(document: dict) -> dict:
    """1 件の記録の段階と、まだ尋ねていない項目を返す。"""
    version = document.get("schema_version")
    listed = document.get("not_recalled")
    listed = (
        {name for name in listed if isinstance(name, str)}
        if isinstance(listed, list)
        else set()
    )
    open_fields = [
        name
        for name in ORGANIZE_FIELDS
        if document.get(name) is None and name not in listed
    ]
    info: dict[str, Any] = {
        "episode_id": document.get("episode_id"),
        "headline": document.get("headline"),
        "theme": document.get("theme"),
        "career_entry": document.get("career_entry"),
        "schema_version": version,
        "recorded_at": document.get("recorded_at"),
        "open_fields": open_fields,
    }
    # ほかの値は、最も新しい版の記録として読む。
    if version in LEGACY_VERSIONS:
        info.update(
            {"stage": "legacy", "rounds_done": [], "rounds_open": [], "open_keys": {}}
        )
        return info
    deep_dive = document.get("deep_dive")
    rounds = deep_dive.get("rounds") if isinstance(deep_dive, dict) else None
    done = [name for name in ROUNDS if isinstance(rounds, list) and name in rounds]
    open_keys = _open_keys(document)
    actions = document.get("actions")
    single = isinstance(actions, list) and len(actions) == 1
    info.update(
        {
            "stage": "organized"
            if not isinstance(deep_dive, dict)
            else "deepened"
            if len(done) == len(ROUNDS)
            else "deepening",
            "focus": deep_dive.get("focus") if isinstance(deep_dive, dict) else None,
            "rounds_done": done,
            # 行動が 1 件の記録には「ほかの行動」がないので、次のまとまりには挙げない。
            "rounds_open": [
                name
                for name in ROUNDS
                if name not in done
                and not (name == "actions" and single and not open_keys["actions"])
            ],
            "open_keys": {name: keys for name, keys in open_keys.items() if keys},
        }
    )
    return info


def _squeeze(text: str) -> str:
    """NFKC で正規化し、空白を除く。見出しと行の名前を比べるのに使う。"""
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))


def _whole_job(document: dict, entry: dict | None) -> str | None:
    """記録が仕事全体をまとめているとき、その理由を返す。1 件のやったことの記録なら None を返す。"""
    if entry is None:
        return None
    headline = document.get("headline")
    if (
        isinstance(headline, str)
        and entry["label"]
        and _squeeze(headline) == _squeeze(entry["label"])
    ):
        return "見出しが仕事の名前と同じ"
    actions = document.get("actions")
    lines = (
        [a.get("did") for a in actions if isinstance(a, dict)]
        if isinstance(actions, list)
        else []
    )
    quoted = sum(
        1
        for line in lines
        if isinstance(line, str) and _squeeze(line) in entry["work_quotes"]
    )
    # 1 件のやったことの記録が書類から引くのは、その候補の 1 文までである。
    return f"行動に書類の文が {quoted} 件ある" if quoted >= 2 else None


def _map_entries(path: str) -> tuple[list[dict], list[str]]:
    """経歴の一覧から、(行の配列, 読めなかった項目の説明) を返す。

    行は、行の番号、時期、所属・案件の引用、書類の文（statements の引用）を持つ。
    """
    document = json.loads(load_text(path))
    if not isinstance(document, dict):
        return [], ["--map: 経歴の一覧のルートがオブジェクトでない"]
    entries = document.get("entries")
    if not isinstance(entries, list):
        return [], ["--map: entries が配列でない"]
    rows: list[dict] = []
    problems: list[str] = []
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict) or not isinstance(entry.get("entry_id"), str):
            problems.append(
                f"--map: entries[{i}]: entry_id が文字列でないので、一覧に含めない"
            )
            continue
        label, period, statements = (
            entry.get("label"),
            entry.get("period"),
            entry.get("statements"),
        )
        quoted = label.get("quote") if isinstance(label, dict) else None
        if quoted is not None and not isinstance(quoted, str):
            problems.append(f"--map: entries[{i}].label.quote が文字列でない")
            quoted = None
        rows.append(
            {
                "entry_id": entry["entry_id"],
                "label": quoted,
                "period": period.get("quote") if isinstance(period, dict) else None,
                "work_quotes": {
                    _squeeze(s["quote"])
                    for s in (statements if isinstance(statements, list) else [])
                    if isinstance(s, dict) and isinstance(s.get("quote"), str)
                },
            }
        )
    return rows, problems


def collect(directory: str, map_path: str | None = None) -> dict:
    """episodes ディレクトリを読み、一覧のもとになる値を返す。"""
    # まだ 1 件も書いていないときはディレクトリがない。空の一覧として扱う。
    names = sorted(os.listdir(directory)) if os.path.exists(directory) else []
    problems: list[str] = []
    episodes: list[dict] = []
    documents: dict[str, dict] = {}
    recorded: set[str] = set()
    for name in names:
        match = _RECORD_RE.fullmatch(name)
        if not match:
            continue
        recorded.add(match.group(1))
        try:
            document = json.loads(load_text(os.path.join(directory, name)))
        except (OSError, ValueError) as e:
            problems.append(f"{name}: 記録を JSON として読めない: {e}")
            continue
        if not isinstance(document, dict):
            problems.append(f"{name}: ルートがオブジェクトでない")
            continue
        info = describe(document)
        info["episode_id"] = match.group(1)
        if info["schema_version"] not in KNOWN_SCHEMA_VERSIONS:
            problems.append(
                f"{name}: schema_version が {', '.join(KNOWN_SCHEMA_VERSIONS)} のいずれでもないので、"
                f"{KNOWN_SCHEMA_VERSIONS[-1]} の記録として読む"
            )
        if info["theme"] not in THEMES:
            problems.append(f"{name}: theme は {', '.join(THEMES)} のいずれかで書く")
            if not isinstance(info["theme"], str):
                info["theme"] = None
        if info["career_entry"] is not None and not isinstance(
            info["career_entry"], str
        ):
            problems.append(f"{name}: career_entry は文字列か null で書く")
            info["career_entry"] = None
        episodes.append(info)
        documents[match.group(1)] = document
    in_progress = sorted(
        m.group(1)
        for m in (_ANSWERS_RE.fullmatch(name) for name in names)
        if m and m.group(1) not in recorded
    )
    candidates: list[dict] = []
    if CANDIDATES_FILE in names:
        try:
            candidates, found = read_candidates(
                load_text(os.path.join(directory, CANDIDATES_FILE))
            )
            problems += found
        except (OSError, ValueError) as e:
            problems.append(f"{CANDIDATES_FILE}: 読めない: {e}")
    for c in candidates:
        if (
            c["episode_id"]
            and c["episode_id"] not in recorded
            and c["episode_id"] not in in_progress
        ):
            problems.append(
                f"{CANDIDATES_FILE}: {c['candidate_id']} のエピソード {c['episode_id']} には、記録も回答のファイルもない"
            )
    by_theme = {
        theme: sum(1 for e in episodes if e["theme"] == theme) for theme in THEMES
    }
    entries: list[dict] = []
    if map_path:
        try:
            entries, found = _map_entries(map_path)
            problems += found
        except (OSError, ValueError) as e:
            problems.append(f"--map: 経歴の一覧を読めない: {e}")
    rows = {entry["entry_id"]: entry for entry in entries}
    for info in episodes:
        info["whole_job"] = _whole_job(
            documents[info["episode_id"]], rows.get(info["career_entry"])
        )
    for entry in entries:
        del entry["work_quotes"]
        listed = [c for c in candidates if c["career_entry"] == entry["entry_id"]]
        entry["episodes"] = [
            e["episode_id"] for e in episodes if e["career_entry"] == entry["entry_id"]
        ]
        entry["candidates"] = [
            c["candidate_id"]
            for c in listed
            if c["episode_id"] is None and not c["dropped"]
        ]
        entry["listed"] = len(listed)
        entry["listed_by_user"] = sum(1 for c in listed if c["origin"] in USER_ORIGINS)
        entry["episode_headlines"] = {
            e["episode_id"]: e["headline"]
            if isinstance(e["headline"], str) and e["headline"].strip()
            else None
            for e in episodes
            if e["episode_id"] in entry["episodes"]
        }
    return {
        "episodes": episodes,
        "in_progress": in_progress,
        "candidates_open": [
            c for c in candidates if c["episode_id"] is None and not c["dropped"]
        ],
        "candidates": candidates,
        "by_theme": by_theme,
        "career_entries": entries,
        "problems": problems,
    }


def _key_label(key: str) -> str:
    return FIELD_LABELS.get(key, key)


def _stage_label(info: dict) -> str:
    if info["stage"] == "legacy":
        return "整理・深掘り済み（旧形式）"
    if info["stage"] == "organized":
        return "整理済み"
    return f"深掘り {len(info['rounds_done'])}/{len(ROUNDS)}"


def _next_label(info: dict) -> str:
    parts: list[str] = []
    if info.get("whole_job"):
        parts.append(
            f"{WHOLE_JOB}（{info['whole_job']}）。この仕事でやったことを洗い出し、1 件ずつの記録に分ける"
        )
    if info["open_fields"]:
        parts.append(
            "未整理の項目: " + "、".join(_key_label(k) for k in info["open_fields"])
        )
    if info["stage"] == "legacy":
        parts.append(
            "新しい項目（具体的な進め方、前の状態・期間・人数、自分の貢献、きっかけ）は深掘りで追加できる"
        )
    elif info["rounds_open"]:
        parts.append(
            "深掘りの残り: "
            + "、".join(ROUND_LABELS[name] for name in info["rounds_open"])
        )
    stale = [
        key
        for name in info.get("rounds_done", [])
        for key in info.get("open_keys", {}).get(name, [])
    ]
    if stale:
        parts.append("未回答の質問: " + "、".join(stale))
    return "。".join(parts) if parts else "なし"


def format_report(status: dict, directory: str) -> str:
    lines = [f"エピソードの一覧: {directory}", ""]
    if status["episodes"]:
        lines += [
            "| ID | 見出し | テーマ | 経歴 | 段階 | 次に伺うこと |",
            "|---|---|---|---|---|---|",
        ]
        for info in status["episodes"]:
            headline = " ".join(str(info["headline"] or "").splitlines()).replace(
                "|", "\\|"
            )
            lines.append(
                f"| {info['episode_id']} | {headline} | {THEME_LABELS.get(info['theme'], info['theme'])} | "
                f"{info['career_entry'] or '-'} | {_stage_label(info)} | {_next_label(info)} |"
            )
    else:
        lines.append("記録済みのエピソードはない。")
    if status["in_progress"]:
        lines += [
            "",
            "聞き取り中（回答済み・未記録）: " + "、".join(status["in_progress"]),
        ]
    if status["candidates_open"]:
        lines += ["", "未記録の候補:"]
        lines += [
            f"- {c['candidate_id']} [{c['career_entry'] or '-'}] {c['line']}"
            + ("" if c["origin"] in (OWN_WORDS, "") else f"（{c['origin']}）")
            for c in status["candidates_open"]
        ]
    lines += [
        "",
        "テーマ別の件数: "
        + "、".join(
            f"{THEME_LABELS[theme]} {count} 件"
            for theme, count in status["by_theme"].items()
        ),
    ]
    if status["career_entries"]:
        lines += ["", "経歴一覧の行別:"]
        for entry in status["career_entries"]:
            period = f"{entry['period']} " if entry["period"] else ""
            held = (
                "、".join(
                    f"{episode_id}「{' '.join(headline.splitlines())}」"
                    if headline
                    else episode_id
                    for episode_id, headline in entry["episode_headlines"].items()
                )
                or "0 件"
            )
            waiting = (
                f"（候補 {'、'.join(entry['candidates'])}）"
                if entry["candidates"]
                else ""
            )
            listed = f"やったこと {entry['listed']} 件"
            listed += (
                f"（本人とメモの追加 {entry['listed_by_user']} 件）"
                if entry["listed_by_user"]
                else "、洗い出し前"
            )
            lines.append(
                f"- {entry['entry_id']} {period}{entry['label'] or ''}: {listed}、記録 {held}{waiting}"
            )
    if status["problems"]:
        lines += ["", "読み取れなかった項目:"] + [f"- {p}" for p in status["problems"]]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        with contextlib.suppress(AttributeError, ValueError):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="洗い出したやったこと（候補）、整理、深掘りの進み具合を一覧にする"
    )
    parser.add_argument(
        "directory", help="episodes ディレクトリ（jc_config.py --path episodes）"
    )
    parser.add_argument("--map", help="経歴の一覧 career/map.json。行ごとの件数を示す")
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    try:
        status = collect(args.directory, args.map)
    except OSError as e:
        message = f"ディレクトリを読めない: {e}"
        print(
            json.dumps({"status": "ERROR", "message": message}, ensure_ascii=False)
            if args.json
            else message
        )
        return 2
    if args.json:
        print(json.dumps(status, ensure_ascii=False, indent=2))
    else:
        print(format_report(status, args.directory))
    return 0


if __name__ == "__main__":
    sys.exit(main())
