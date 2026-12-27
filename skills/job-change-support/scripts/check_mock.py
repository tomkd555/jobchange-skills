"""job-change-support: 模擬面接の回答（talks/{求人 ID}/mock/{YYYYMMDD}-{n}.md）を、エピソードの回答と照らす機械的な（非LLM）ツール。

標準ライブラリのみで、模擬面接のファイルのうち「>」で始まる行（利用者の回答）を読み、
validate_document.py と同じ 4 種類の項目（数値、英字の言葉、カタカナの言葉、名称）を取り出す。
どの回答のファイル（episodes/{エピソード ID}.answers.md）にもない項目を、最初に現れた行の番号とともに示す。
応募先の資料（--target）にある項目は、応募先についての言葉なので示さない。
仕様の原本は references/episode-format.md である。示すのは記録との違いだけで、回答の評価はしない。

CLI:
    python check_mock.py <mock.md> --answers <answers.md> [--answers <answers.md> ...]
        [--target <応募先の資料> ...] [--json]

終了コード: 0 = 示す項目なし、1 = 示す項目あり、2 = ファイルを読めない、または回答の行がない
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import sys
import unicodedata
from typing import Callable, Sequence

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validate_document import Source, extract, load_target, load_text  # noqa: E402

ANSWER_PREFIX = ">"


def answer_lines(mock: str) -> list[tuple[int, str]]:
    """模擬面接のファイルから、利用者の回答の行を (行番号, 本文) で返す。行番号は LF で数える。"""
    lines: list[tuple[int, str]] = []
    for number, line in enumerate(mock.split("\n"), start=1):
        stripped = line.lstrip()
        if stripped.startswith(ANSWER_PREFIX):
            lines.append((number, stripped[len(ANSWER_PREFIX) :].strip()))
    return lines


def check(mock: str, answers: Sequence[str], targets: Sequence[str] = ()) -> list[dict]:
    """回答のどのファイルにも、応募先の資料にもない項目を、最初に現れた行ごとに返す。"""
    sources = [Source(text) for text in (*answers, *targets)]
    found: list[dict] = []
    seen: set[str] = set()
    for number, line in answer_lines(mock):
        for item in extract(unicodedata.normalize("NFKC", line)):
            key = item.text.casefold()
            if key in seen:
                continue
            seen.add(key)
            if any(source.has(item) for source in sources):
                continue
            found.append({"line": number, "kind": item.kind, "text": item.text})
    return found


def format_report(items: list[dict], path: str) -> str:
    lines = [f"照合対象: {path}"]
    lines += [
        f"[記録の回答にない] {i['line']} 行目: {i['kind']}「{i['text']}」"
        for i in items
    ]
    lines.append(f"結果: 記録の回答にない項目 {len(items)} 件")
    return "\n".join(lines)


def _load(loader: Callable[[str], str], path: str) -> str:
    """読めないファイルの名前を、例外の文に加える。"""
    try:
        return loader(path)
    except (OSError, ValueError) as e:
        raise ValueError(f"{path}: {e}") from e


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        with contextlib.suppress(AttributeError, ValueError):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="模擬面接の回答から、エピソードの回答のファイルにない数値と名称を示す"
    )
    parser.add_argument(
        "path", help="模擬面接のファイル talks/{求人 ID}/mock/{YYYYMMDD}-{n}.md"
    )
    parser.add_argument(
        "--answers",
        action="append",
        required=True,
        help="回答のファイル episodes/{エピソード ID}.answers.md。複数回指定できる",
    )
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="応募先の資料（posting-check.json、report.md）。複数回指定できる",
    )
    parser.add_argument("--json", action="store_true", help="結果を JSON で出力する")
    args = parser.parse_args(argv)
    try:
        mock = _load(load_text, args.path)
        answers = [_load(load_text, p) for p in args.answers]
        targets = [_load(load_target, p) for p in args.target]
    except (OSError, ValueError) as e:
        print(f"ファイルを読めない: {e}", file=sys.stderr)
        return 2
    if not answer_lines(mock):
        print(
            f"回答の行（「{ANSWER_PREFIX}」で始まる行）がない: {args.path}",
            file=sys.stderr,
        )
        return 2
    items = check(mock, answers, targets)
    if args.json:
        print(
            json.dumps(
                {"path": args.path, "items": items}, ensure_ascii=False, indent=2
            )
        )
    else:
        print(format_report(items, args.path))
    return 1 if items else 0


if __name__ == "__main__":
    sys.exit(main())
