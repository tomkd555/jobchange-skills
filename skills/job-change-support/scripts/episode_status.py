"""job-change-support: エピソードの進み具合（候補、整理、深掘り）を一覧にする機械的な（非LLM）ツール。

標準ライブラリのみで、episodes/ にある記録（{エピソード ID}.json）、回答のファイル（{エピソード ID}.answers.md）、
候補の一覧（candidates.md）を読み、次のことを示す。評価はしない。示すのはファイルにある状態だけである。

- エピソードごとの段階（整理済み、深掘りのまとまりの数）と、まだ尋ねていない項目
- 回答のファイルだけがあり、記録がまだないエピソード（聞き取りの途中）
- 記録がまだない候補
- テーマごと、経歴の一覧の行ごとの件数（--map を付けたとき、エピソードのない行も示す）

仕様の原本は references/episode-format.md である。まとまりと項目の対応は validate_episode.py と同じものを使う。

CLI:
    python episode_status.py <episodes ディレクトリ> [--map <career/map.json>] [--json]

終了コード: 0 = 一覧を出力した（ディレクトリがまだないときは空の一覧）、2 = ディレクトリを読めない
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validate_document import load_text  # noqa: E402
from validate_episode import (  # noqa: E402
    FOCUS_LAYERS, NULLABLE_FIELDS, OTHER_ACTION_LAYERS, ROUND_ANGLES, ROUND_FIELDS, ROUNDS,
    STAGED_VERSIONS, THEMES,
)

CANDIDATES_FILE = "candidates.md"
DROPPED = "見送り"
THEME_LABELS = {
    "success": "成功した仕事",
    "failure": "失敗から学んだ仕事",
    "hardest": "最も難しかった仕事",
    "requirement": "応募先の評価基準",
    "other": "そのほか",
}
ROUND_LABELS = {
    "focus": "山場の行動",
    "result": "結果の裏付け",
    "judgement": "判断と再現",
    "actions": "ほかの行動",
}
FIELD_LABELS = {
    "period": "時期",
    "situation": "状況",
    "role": "役割",
    "task": "目標",
    "success_measure": "達成の判定",
    "constraints": "制約",
    "result": "結果",
    "lesson": "学び",
}
ORGANIZE_FIELDS = tuple(name for name in NULLABLE_FIELDS if name not in ("success_measure", "constraints", "lesson"))
_RECORD_RE = re.compile(r"^(e[0-9]{3})\.json$")
_ANSWERS_RE = re.compile(r"^(e[0-9]{3})\.answers\.md$")
_CANDIDATE_ID_RE = re.compile(r"^k[0-9]{2}$")
_ENTRY_RE = re.compile(r"^c[0-9]{2}$")
_EPISODE_RE = re.compile(r"^e[0-9]{3}$")
_CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")


def read_candidates(text: str) -> tuple[list[dict], list[str]]:
    """候補の一覧の表を読み、(候補の配列, 読めなかった行の説明) を返す。

    表の行は「| k01 | c01 | 利用者の書いた 1 行 | e001 |」の形である。経歴の欄は c と 2 桁の数字か「-」、
    エピソードの欄は e と 3 桁の数字か、空か、「見送り」である。「見送り」の候補は一覧に残り、
    記録がまだない候補には数えない。本文の「|」は「\\|」と書く。
    """
    candidates: list[dict] = []
    problems: list[str] = []
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip().replace("\\|", "|") for c in _CELL_SPLIT_RE.split(stripped.strip("|"))]
        if not cells or cells[0] in ("No.", "") or set(cells[0]) <= set("-: "):
            continue
        if len(cells) != 4 or not _CANDIDATE_ID_RE.match(cells[0]) or not cells[2]:
            problems.append(f"{CANDIDATES_FILE} {number} 行目: 候補の行は「| k01 | c01 | 出来事 | e001 |」の形で書く")
            continue
        entry = cells[1] if _ENTRY_RE.match(cells[1]) else None
        episode = cells[3] if _EPISODE_RE.match(cells[3]) else None
        if cells[1] not in ("", "-") and entry is None:
            problems.append(f"{CANDIDATES_FILE} {number} 行目: 経歴の欄は c と 2 桁の数字か「-」で書く")
        dropped = cells[3] == DROPPED
        if cells[3] not in ("", "-", DROPPED) and episode is None:
            problems.append(f"{CANDIDATES_FILE} {number} 行目: エピソードの欄は e と 3 桁の数字か、空か、「{DROPPED}」で書く")
        candidates.append({
            "candidate_id": cells[0], "career_entry": entry, "line": cells[2], "episode_id": episode, "dropped": dropped,
        })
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
    listed = {name for name in listed if isinstance(name, str)} if isinstance(listed, list) else set()
    actions = document.get("actions")
    actions = [a for a in actions if isinstance(a, dict)] if isinstance(actions, list) else []
    deep_dive = document.get("deep_dive")
    focus = deep_dive.get("focus") if isinstance(deep_dive, dict) else None
    if not isinstance(focus, int) or isinstance(focus, bool) or not 0 <= focus < len(actions):
        focus = None
    found: dict[str, list[str]] = {name: [] for name in ROUNDS}
    for index, action in enumerate(actions):
        name, layers = ("focus", FOCUS_LAYERS) if index == focus else ("actions", OTHER_ACTION_LAYERS)
        found[name] += [f"actions[{index}].{layer}" for layer in layers if action.get(layer) is None]
    answers = _angle_answers(document)
    for name, fields in ROUND_FIELDS.items():
        found[name] += [field for field in fields if document.get(field) is None]
    for name, angles in ROUND_ANGLES.items():
        found[name] += [f"angles.{angle}" for angle in angles if answers.get(angle) is None]
    return {name: [key for key in keys if key not in listed] for name, keys in found.items()}


def describe(document: dict) -> dict:
    """1 件の記録の段階と、まだ尋ねていない項目を返す。"""
    version = document.get("schema_version")
    listed = document.get("not_recalled")
    listed = set(listed) if isinstance(listed, list) and all(isinstance(n, str) for n in listed) else set()
    open_fields = [name for name in ORGANIZE_FIELDS if document.get(name) is None and name not in listed]
    info: dict[str, Any] = {
        "episode_id": document.get("episode_id"),
        "headline": document.get("headline"),
        "theme": document.get("theme"),
        "career_entry": document.get("career_entry"),
        "schema_version": version,
        "recorded_at": document.get("recorded_at"),
        "open_fields": open_fields,
    }
    if version not in STAGED_VERSIONS:
        # 1.0 から 1.2 の記録は、整理と深掘りを 1 回の聞き取りで書いたものである。
        info.update({"stage": "legacy", "rounds_done": [], "rounds_open": [], "open_keys": {}})
        return info
    deep_dive = document.get("deep_dive")
    rounds = deep_dive.get("rounds") if isinstance(deep_dive, dict) else None
    done = [name for name in ROUNDS if isinstance(rounds, list) and name in rounds]
    open_keys = _open_keys(document)
    actions = document.get("actions")
    single = isinstance(actions, list) and len(actions) == 1
    info.update({
        "stage": "organized" if not isinstance(deep_dive, dict) else "deepened" if len(done) == len(ROUNDS) else "deepening",
        "focus": deep_dive.get("focus") if isinstance(deep_dive, dict) else None,
        "rounds_done": done,
        # 行動が 1 件の記録には「ほかの行動」がないので、次のまとまりには挙げない。
        "rounds_open": [name for name in ROUNDS if name not in done and not (name == "actions" and single and not open_keys["actions"])],
        "open_keys": {name: keys for name, keys in open_keys.items() if keys},
    })
    return info


def _map_entries(path: str) -> list[dict]:
    """経歴の一覧から、行の番号、時期、所属・案件の引用を返す。"""
    document = json.loads(load_text(path))
    entries = document.get("entries") if isinstance(document, dict) else None
    rows: list[dict] = []
    for entry in entries if isinstance(entries, list) else []:
        if not isinstance(entry, dict):
            continue
        label, period = entry.get("label"), entry.get("period")
        rows.append({
            "entry_id": entry.get("entry_id"),
            "label": label.get("quote") if isinstance(label, dict) else None,
            "period": period.get("quote") if isinstance(period, dict) else None,
        })
    return rows


def collect(directory: str, map_path: str | None = None) -> dict:
    """episodes ディレクトリを読み、一覧のもとになる値を返す。"""
    # まだ 1 件も書いていないときはディレクトリがない。空の一覧として扱う。
    names = sorted(os.listdir(directory)) if os.path.exists(directory) else []
    problems: list[str] = []
    episodes: list[dict] = []
    recorded: set[str] = set()
    for name in names:
        match = _RECORD_RE.match(name)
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
        episodes.append(info)
    in_progress = sorted(
        m.group(1) for m in (_ANSWERS_RE.match(name) for name in names) if m and m.group(1) not in recorded
    )
    candidates: list[dict] = []
    if CANDIDATES_FILE in names:
        try:
            candidates, found = read_candidates(load_text(os.path.join(directory, CANDIDATES_FILE)))
            problems += found
        except (OSError, ValueError) as e:
            problems.append(f"{CANDIDATES_FILE}: 読めない: {e}")
    by_theme = {theme: sum(1 for e in episodes if e["theme"] == theme) for theme in THEMES}
    entries: list[dict] = []
    if map_path:
        try:
            entries = _map_entries(map_path)
        except (OSError, ValueError) as e:
            problems.append(f"--map: 経歴の一覧を読めない: {e}")
    for entry in entries:
        entry["episodes"] = [e["episode_id"] for e in episodes if e["career_entry"] == entry["entry_id"]]
        entry["candidates"] = [
            c["candidate_id"] for c in candidates if c["career_entry"] == entry["entry_id"] and c["episode_id"] is None and not c["dropped"]
        ]
    return {
        "episodes": episodes,
        "in_progress": in_progress,
        "candidates_open": [c for c in candidates if c["episode_id"] is None and not c["dropped"]],
        "candidates": candidates,
        "by_theme": by_theme,
        "career_entries": entries,
        "problems": problems,
    }


def _key_label(key: str) -> str:
    return FIELD_LABELS.get(key, key)


def _stage_label(info: dict) -> str:
    if info["stage"] == "legacy":
        return f"整理と深掘り済み（schema {info['schema_version']}）"
    if info["stage"] == "organized":
        return "整理済み"
    return f"深掘り {len(info['rounds_done'])}/{len(ROUNDS)}"


def _next_label(info: dict) -> str:
    parts: list[str] = []
    if info["open_fields"]:
        parts.append("整理の残り: " + "、".join(_key_label(k) for k in info["open_fields"]))
    if info["stage"] == "legacy":
        parts.append("新しい項目（具体的な進め方、成果の前提、自分の貢献、きっかけ）は深掘りで追加できる")
    elif info["rounds_open"]:
        parts.append("深掘りの残り: " + "、".join(ROUND_LABELS[name] for name in info["rounds_open"]))
    stale = [key for name in info.get("rounds_done", []) for key in info.get("open_keys", {}).get(name, [])]
    if stale:
        parts.append("終えたまとまりの未回答: " + "、".join(stale))
    return "。".join(parts) if parts else "なし"


def format_report(status: dict, directory: str) -> str:
    lines = [f"エピソードの一覧: {directory}", ""]
    if status["episodes"]:
        lines += ["| ID | 見出し | テーマ | 経歴 | 段階 | 次に聞くこと |", "|---|---|---|---|---|---|"]
        for info in status["episodes"]:
            headline = str(info["headline"] or "").replace("|", "\\|")
            lines.append(
                f"| {info['episode_id']} | {headline} | {THEME_LABELS.get(info['theme'], info['theme'])} | "
                f"{info['career_entry'] or '-'} | {_stage_label(info)} | {_next_label(info)} |"
            )
    else:
        lines.append("記録済みのエピソードはない。")
    if status["in_progress"]:
        lines += ["", "聞き取りの途中（回答があり、記録がまだない）: " + "、".join(status["in_progress"])]
    if status["candidates_open"]:
        lines += ["", "記録がまだない候補:"]
        lines += [
            f"- {c['candidate_id']} [{c['career_entry'] or '-'}] {c['line']}" for c in status["candidates_open"]
        ]
    lines += ["", "テーマごとの件数: " + "、".join(
        f"{THEME_LABELS[theme]} {count} 件" for theme, count in status["by_theme"].items()
    )]
    if status["career_entries"]:
        lines += ["", "経歴の一覧の行ごと:"]
        for entry in status["career_entries"]:
            period = f"{entry['period']} " if entry["period"] else ""
            held = "、".join(entry["episodes"]) if entry["episodes"] else "0 件"
            waiting = f"（候補 {'、'.join(entry['candidates'])}）" if entry["candidates"] else ""
            lines.append(f"- {entry['entry_id']} {period}{entry['label'] or ''}: {held}{waiting}")
    if status["problems"]:
        lines += ["", "読めなかったもの:"] + [f"- {p}" for p in status["problems"]]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(description="エピソードの候補、整理、深掘りの進み具合を一覧にする")
    parser.add_argument("directory", help="episodes ディレクトリ（jc_config.py --path episodes）")
    parser.add_argument("--map", help="経歴の一覧 career/map.json。行ごとの件数を示す")
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    try:
        status = collect(args.directory, args.map)
    except OSError as e:
        message = f"ディレクトリを読めない: {e}"
        print(json.dumps({"status": "ERROR", "message": message}, ensure_ascii=False) if args.json else message)
        return 2
    if args.json:
        print(json.dumps(status, ensure_ascii=False, indent=2))
    else:
        print(format_report(status, args.directory))
    return 0


if __name__ == "__main__":
    sys.exit(main())
