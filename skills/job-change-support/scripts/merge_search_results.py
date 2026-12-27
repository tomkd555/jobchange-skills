"""job-change-job-search: 検索担当と Chrome 読取の partial ファイルを 1 つの job_search_results.json へ統合するツール。

検索担当は `job_search_results.partial-searcher.json`、本体セッションは Chrome で読んだページを
`job_search_results.partial-chrome.json` に書く。本ツールはそれらを読み、重複を除いて
`job_search_results.json` を書き出す。仕様の原本は references/job-search-format.md の
「Partial files and the merge」である。

CLI:
    python merge_search_results.py <search_dir> [--json]
    python merge_search_results.py <search_dir> --cleanup [--json]

`--cleanup` は partial ファイルを削除する（統合しない）。検証が PASS した後に実行する。

終了コード: 0 = 成功、1 = partial が無い、または partial を読み込めない
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys
import unicodedata
from typing import Any

from validate_job_search_results import normalize_company_key

_PARTIAL_GLOB = "job_search_results.partial-*.json"
_PARTIAL_SEARCHER = "job_search_results.partial-searcher.json"
_OUTPUT = "job_search_results.json"
_HEADER_KEYS = (
    "schema_version",
    "search_id",
    "mode",
    "executed_at",
    "conditions",
    "baseline",
)


def _normalize_title(title: Any) -> str:
    """空白（全角・半角）を全て除き、小文字にする。"""
    return "".join(str(title).split()).lower() if title is not None else ""


def _normalize_field(value: Any) -> str | None:
    """NFKC で正規化して空白を全て除く。無い値、null、空白だけの値は None にする。"""
    if value is None:
        return None
    return "".join(unicodedata.normalize("NFKC", str(value)).split()) or None


def _removed_note(r: dict) -> str:
    title = " ".join(str(r["title"]).split())
    return f"重複として除いた求人: {title}（{r.get('url') or 'URL なし'}）"


def _partial_paths(search_dir: str) -> list[str]:
    # 検索担当の partial を先頭に置き、結果の並びと「最初を残す」重複排除の優先を検索担当にする。
    return sorted(
        glob.glob(os.path.join(glob.escape(search_dir), _PARTIAL_GLOB)),
        key=lambda p: (os.path.basename(p) != _PARTIAL_SEARCHER, p),
    )


def _load_partials(paths: list[str], errors: list[str]) -> list[tuple[str, dict]]:
    partials = []
    for path in paths:
        try:
            with open(path, "r", encoding="utf-8-sig") as f:
                doc = json.load(f)
            if not isinstance(doc, dict):
                raise ValueError("ルート要素はオブジェクトでなければならない")
        except (OSError, ValueError) as exc:
            errors.append(f"{os.path.basename(path)} を読み込めない（{exc}）")
            continue
        partials.append((path, doc))
    return partials


def _check_types(partials: list[tuple[str, dict]], errors: list[str]) -> None:
    """統合の処理が読む項目の型を調べる。無い項目と null は空として扱う。"""
    for path, doc in partials:
        name = os.path.basename(path)
        for key, typ in (
            ("results", list),
            ("search_log", list),
            ("derivations", list),
            ("coverage_notes", str),
            ("open_questions", list),
        ):
            if doc.get(key) is not None and not isinstance(doc[key], typ):
                errors.append(f"{name} の {key} は {typ.__name__} でなければならない")
        derivations = doc.get("derivations")
        for d in derivations if isinstance(derivations, list) else []:
            if isinstance(d, dict) and not isinstance(d.get("lane"), (str, type(None))):
                errors.append(
                    f"{name} の derivations の lane は str でなければならない"
                )


def _derivation_body(d: Any) -> Any:
    return (
        (d.get("changed_conditions"), d.get("rationale")) if isinstance(d, dict) else d
    )


def merge(search_dir: str) -> dict:
    """統合して書き出し、{status, errors, warnings, result_count, removed_count, output_path} を返す。"""
    out: dict[str, Any] = {
        "status": "FAIL",
        "errors": [],
        "warnings": [],
        "result_count": 0,
        "removed_count": 0,
        "output_path": None,
    }
    paths = _partial_paths(search_dir)
    if not paths:
        out["errors"].append(f"{_PARTIAL_GLOB} が {search_dir} に無い")
        return out
    partials = _load_partials(paths, out["errors"])
    _check_types(partials, out["errors"])
    if out["errors"]:
        return out

    base = next(
        (d for p, d in partials if os.path.basename(p) == _PARTIAL_SEARCHER),
        partials[0][1],
    )
    merged: dict[str, Any] = {k: base[k] for k in _HEADER_KEYS if k in base}
    for path, doc in partials:
        for key in ("search_id", "mode", "executed_at", "conditions"):
            if doc.get(key) != base.get(key):
                out["warnings"].append(
                    f"{os.path.basename(path)} の {key} が異なる（検索担当の partial を優先する）"
                )

    results: list[dict] = []
    seen: set[tuple[str | None, ...]] = set()
    removed: list[str] = []
    search_log: list = []
    derivations: list = []
    lanes: dict[Any, Any] = {}
    notes: list[str] = []
    questions: list = []
    for path, doc in partials:
        for r in doc.get("results") or []:
            fields = r if isinstance(r, dict) else {}
            name_key = (
                normalize_company_key(fields.get("company_name")),
                _normalize_title(fields.get("title")),
            )
            # 名前か題名が無い求人は同じかどうかを判定できないので、残す
            if all(name_key):
                key = (
                    *name_key,
                    _normalize_field(fields.get("location")),
                    _normalize_field(fields.get("salary_range")),
                )
                if key in seen:
                    removed.append(_removed_note(fields))
                    continue
                seen.add(key)
            results.append(r)
        search_log.extend(doc.get("search_log") or [])
        for d in doc.get("derivations") or []:
            lane = d.get("lane") if isinstance(d, dict) else None
            if lane in lanes:
                if _derivation_body(d) != _derivation_body(lanes[lane]):
                    out["warnings"].append(
                        f"{os.path.basename(path)} の lane {lane} の derivations が異なるので除いた"
                    )
                continue
            lanes[lane] = d
            derivations.append(d)
        if doc.get("coverage_notes"):
            notes.append(doc["coverage_notes"])
        for q in doc.get("open_questions") or []:
            if q not in questions:
                questions.append(q)

    if removed:
        notes += [*removed, f"重複 {len(removed)} 件を除いた"]
    coverage = "\n".join(notes)
    merged.update(
        derivations=derivations,
        results=results,
        search_log=search_log,
        coverage_notes=coverage,
        open_questions=questions,
    )

    output_path = os.path.join(search_dir, _OUTPUT)
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(merged, f, ensure_ascii=False, indent=2)
            f.write("\n")
    except OSError as exc:
        out["errors"].append(f"{output_path} へ書き込めない（{exc}）")
        return out
    out.update(
        status="OK",
        result_count=len(results),
        removed_count=len(removed),
        output_path=output_path,
    )
    return out


def cleanup(search_dir: str) -> dict:
    paths = _partial_paths(search_dir)
    if paths and not os.path.isfile(os.path.join(search_dir, _OUTPUT)):
        error = f"{_OUTPUT} が無いので partial を削除しない: {search_dir}"
        return {"status": "FAIL", "errors": [error], "warnings": [], "deleted": []}
    for p in paths:
        os.remove(p)
    return {
        "status": "OK",
        "errors": [],
        "warnings": [],
        "deleted": [os.path.basename(p) for p in paths],
    }


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    parser = argparse.ArgumentParser(
        description="job-change-job-search partial 統合ツール"
    )
    parser.add_argument(
        "search_dir", help="job_search_results.partial-*.json があるディレクトリ"
    )
    parser.add_argument(
        "--cleanup",
        action="store_true",
        help="partial ファイルを削除する（統合しない）",
    )
    parser.add_argument("--json", action="store_true", help="結果をJSON形式で出力する")
    args = parser.parse_args(argv)

    out = cleanup(args.search_dir) if args.cleanup else merge(args.search_dir)
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    elif out["errors"]:
        print("統合結果: FAIL")
        for e in out["errors"]:
            print(f"[ERROR] {e}")
    elif args.cleanup:
        print(f"partial {len(out['deleted'])} 件を削除した")
    else:
        print(
            f"統合結果: OK（結果 {out['result_count']} 件、重複 {out['removed_count']} 件を除去）-> {out['output_path']}"
        )
        for w in out["warnings"]:
            print(f"[WARN] {w}")
    return 1 if out["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
