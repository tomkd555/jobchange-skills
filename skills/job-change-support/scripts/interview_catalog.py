"""面接の質問と回答の型の辞書（references/interview-question-templates.md）と、
話し言葉の言い換えの表（references/spoken-style.md）を読み込むモジュール。

原本は Markdown の表だけである。validate_script.py と interview_status.py は、このモジュールを通して
質問の ID、回答の型、型の要素、目安の秒数と上限の秒数、音読のあとに自分で確かめる点、最終チェックリストの項目、
言い換えの表を参照する。定数のコピーを持たないため、
表を直せば検証と一覧の両方に反映される。

使い方:
    from interview_catalog import load_catalog, load_style
    catalog = load_catalog()
    template = catalog.templates["leaving_reason"]
    question = catalog.questions["S006"]
    rules = load_style()
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field

_HERE = os.path.dirname(os.path.abspath(__file__))
_REFERENCES = os.path.join(os.path.dirname(_HERE), "references")
DEFAULT_CATALOG_PATH = os.path.join(_REFERENCES, "interview-question-templates.md")
DEFAULT_STYLE_PATH = os.path.join(_REFERENCES, "spoken-style.md")

TEMPLATES_HEADING = "## Templates"
QUESTIONS_HEADING = "## Questions"
CHECKS_HEADING = "## Checks"
SELF_CHECKS_HEADING = "## Self-checks"
CHECKLIST_HEADING = "## Final checklist"
ALL_TEMPLATES = "all"
STYLE_HEADING = "## Wording the script checks"
SCOPES = ("common", "posting")
LEVELS = ("ERROR", "WARN")
SECONDS_MIN = 10
SECONDS_MAX = 300
# 音読で計った秒数の範囲。上限の秒数（Limit）もこの範囲で書く。
MEASURED_MIN = 1
MEASURED_MAX = 600

_CODE_RE = re.compile(r"`([^`]*)`")
_TEMPLATE_HEADING_RE = re.compile(r"^### `([a-z][a-z0-9_]*)`[ \t]+(.+?)[ \t]*$")
_LENGTH_RE = re.compile(r"^Length:[ \t]*([0-9]+)[ \t]*seconds\b")
_LIMIT_RE = re.compile(r"^Limit:[ \t]*([0-9]+)[ \t]*seconds\b")
_QUESTION_ID_RE = re.compile(r"^S[0-9]{3}$")
_CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")
_SEPARATOR_RE = re.compile(r":?-{2,}:?")
VARIANT_SEPARATOR = "／"


@dataclass(frozen=True)
class Element:
    """回答の型の 1 要素。"""

    key: str
    label: str
    required: bool
    holds: str
    question: str


@dataclass(frozen=True)
class Template:
    """回答の型。要素は話す順に並ぶ。"""

    template_id: str
    label: str
    seconds: int
    elements: tuple[Element, ...]
    limit: int | None = None  # 話す時間の上限の秒数。出典が上限を示す型だけが持つ

    @property
    def keys(self) -> tuple[str, ...]:
        return tuple(e.key for e in self.elements)

    def element(self, key: str) -> Element | None:
        return next((e for e in self.elements if e.key == key), None)


@dataclass(frozen=True)
class Question:
    """辞書の 1 つの質問。"""

    question_id: str
    group: str
    wording: str
    variants: tuple[str, ...]
    intent: str
    template: str
    scope: str  # SCOPES のいずれか
    core: bool


@dataclass(frozen=True)
class Check:
    """メモの内容について確かめる 1 つの点。templates が空なら、どの型にも当てはまる。"""

    key: str
    templates: tuple[str, ...]
    finds: str
    question: str

    def applies_to(self, template_id: str) -> bool:
        return not self.templates or template_id in self.templates


@dataclass(frozen=True)
class SelfCheck:
    """台本を音読したあとに、利用者が自分で確かめる 1 つの点。templates が空なら、どの型にも当てはまる。"""

    key: str
    templates: tuple[str, ...]
    text: str

    def applies_to(self, template_id: str) -> bool:
        return not self.templates or template_id in self.templates


@dataclass(frozen=True)
class ChecklistItem:
    """最終チェックリストの 1 項目。question_ids は、回答を探す順に並ぶ。"""

    label: str
    question_ids: tuple[str, ...]


@dataclass
class Catalog:
    templates: dict[str, Template] = field(default_factory=dict)
    questions: dict[str, Question] = field(default_factory=dict)
    checks: dict[str, Check] = field(default_factory=dict)
    self_checks: dict[str, SelfCheck] = field(default_factory=dict)
    checklist: list[ChecklistItem] = field(default_factory=list)
    path: str = DEFAULT_CATALOG_PATH

    def core_questions(self) -> tuple[Question, ...]:
        return tuple(q for q in self.questions.values() if q.core)

    def self_checks_for(self, template_id: str) -> tuple[SelfCheck, ...]:
        return tuple(c for c in self.self_checks.values() if c.applies_to(template_id))


@dataclass(frozen=True)
class StyleRule:
    """話し言葉の言い換えの表の 1 行。pattern は正規表現である。"""

    avoid: str
    say_instead: str
    pattern: re.Pattern[str]
    level: str  # LEVELS のいずれか


def _split_row(line: str) -> list[str]:
    cells = _CELL_SPLIT_RE.split(line.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def _is_separator(cells: list[str]) -> bool:
    return all(_SEPARATOR_RE.fullmatch(c) for c in cells if c)


def _code(cell: str) -> str | None:
    m = _CODE_RE.search(cell)
    return m.group(1) if m else None


def _yes(cell: str, path: str, line: str) -> bool:
    value = cell.strip().lower()
    if value not in ("yes", "no", ""):
        raise ValueError(f"{path}: yes か no で書く: {line}")
    return value == "yes"


def load_catalog(path: str | None = None) -> Catalog:
    """interview-question-templates.md を読み、Catalog を返す。表の構造が崩れていれば ValueError を投げる。"""
    path = path or DEFAULT_CATALOG_PATH
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    catalog = Catalog(path=path)
    part: str | None = (
        None  # "templates" / "questions" / "checks" / "self_checks" / "checklist"
    )
    group = ""
    current: dict | None = None  # 読んでいる途中の型
    header: list[str] | None = None

    def close_template() -> None:
        nonlocal current
        if current is None:
            return
        if current["seconds"] is None:
            raise ValueError(
                f"{path}: 型 {current['id']} に「Length: n seconds」の行がない"
            )
        if not current["elements"]:
            raise ValueError(f"{path}: 型 {current['id']} に要素の表がない")
        catalog.templates[current["id"]] = Template(
            current["id"],
            current["label"],
            current["seconds"],
            tuple(current["elements"]),
            current["limit"],
        )
        current = None

    for line in lines:
        if line.startswith("## "):
            close_template()
            heading = line.strip()
            part = {
                TEMPLATES_HEADING: "templates",
                QUESTIONS_HEADING: "questions",
                CHECKS_HEADING: "checks",
                SELF_CHECKS_HEADING: "self_checks",
                CHECKLIST_HEADING: "checklist",
            }.get(heading)
            group = ""
            header = None
            continue
        if part is None:
            continue
        if line.startswith("### "):
            header = None
            if part == "templates":
                close_template()
                m = _TEMPLATE_HEADING_RE.match(line)
                if not m:
                    raise ValueError(
                        f"{path}: 型の見出しは「### `id` 名前」の形で書く: {line}"
                    )
                if m.group(1) in catalog.templates:
                    raise ValueError(f"{path}: 型の ID が重複している: {m.group(1)}")
                current = {
                    "id": m.group(1),
                    "label": m.group(2),
                    "seconds": None,
                    "limit": None,
                    "elements": [],
                }
            elif part == "questions":
                group = line[4:].strip()
            continue
        if part == "templates" and current is not None:
            m = _LENGTH_RE.match(line)
            if m:
                seconds = int(m.group(1))
                if not SECONDS_MIN <= seconds <= SECONDS_MAX:
                    raise ValueError(
                        f"{path}: 型 {current['id']} の秒数が {SECONDS_MIN}〜{SECONDS_MAX} の外にある"
                    )
                current["seconds"] = seconds
                continue
            m = _LIMIT_RE.match(line)
            if m:
                limit = int(m.group(1))
                if not MEASURED_MIN <= limit <= MEASURED_MAX:
                    raise ValueError(
                        f"{path}: 型 {current['id']} の上限の秒数が {MEASURED_MIN}〜{MEASURED_MAX} の外にある"
                    )
                current["limit"] = limit
                continue
        if not line.startswith("|"):
            header = None
            continue
        cells = _split_row(line)
        if _is_separator(cells):
            continue
        if header is None:
            header = cells
            continue
        if part == "templates":
            if current is None:
                continue
            if len(cells) < 5:
                raise ValueError(f"{path}: 要素の表の列が足りない: {line}")
            key = _code(cells[0])
            if not key:
                raise ValueError(
                    f"{path}: 要素のキーがバックティック囲みでない: {line}"
                )
            if any(e.key == key for e in current["elements"]):
                raise ValueError(
                    f"{path}: 型 {current['id']} の要素のキーが重複している: {key}"
                )
            current["elements"].append(
                Element(key, cells[1], _yes(cells[2], path, line), cells[3], cells[4])
            )
        elif part == "checks":
            if len(cells) < 4:
                raise ValueError(f"{path}: 確かめる点の表の列が足りない: {line}")
            key = _code(cells[0])
            if not key:
                raise ValueError(
                    f"{path}: 確かめる点のキーがバックティック囲みでない: {line}"
                )
            if key in catalog.checks:
                raise ValueError(f"{path}: 確かめる点のキーが重複している: {key}")
            applies = tuple(_CODE_RE.findall(cells[1]))
            if not applies and cells[1].strip() != ALL_TEMPLATES:
                raise ValueError(
                    f"{path}: 当てはまる型は、型の ID か {ALL_TEMPLATES} で書く: {line}"
                )
            catalog.checks[key] = Check(key, applies, cells[2], cells[3])
        elif part == "self_checks":
            if len(cells) < 3 or not cells[2]:
                raise ValueError(f"{path}: 自分で確かめる点の表の列が足りない: {line}")
            key = _code(cells[0])
            if not key:
                raise ValueError(
                    f"{path}: 自分で確かめる点のキーがバックティック囲みでない: {line}"
                )
            if key in catalog.self_checks:
                raise ValueError(f"{path}: 自分で確かめる点のキーが重複している: {key}")
            applies = tuple(_CODE_RE.findall(cells[1]))
            if not applies and cells[1].strip() != ALL_TEMPLATES:
                raise ValueError(
                    f"{path}: 当てはまる型は、型の ID か {ALL_TEMPLATES} で書く: {line}"
                )
            catalog.self_checks[key] = SelfCheck(key, applies, cells[2])
        elif part == "checklist":
            if len(cells) < 2 or not cells[0]:
                raise ValueError(
                    f"{path}: 最終チェックリストの表の列が足りない: {line}"
                )
            question_ids = tuple(v.strip() for v in cells[1].split(",") if v.strip())
            if not question_ids or any(
                not _QUESTION_ID_RE.match(q) for q in question_ids
            ):
                raise ValueError(
                    f"{path}: 最終チェックリストの質問は、質問の ID をコンマで区切って書く: {line}"
                )
            if any(item.label == cells[0] for item in catalog.checklist):
                raise ValueError(
                    f"{path}: 最終チェックリストの項目が重複している: {cells[0]}"
                )
            catalog.checklist.append(ChecklistItem(cells[0], question_ids))
        else:
            if len(cells) < 7:
                raise ValueError(f"{path}: 質問の表の列が足りない: {line}")
            question_id = cells[0]
            if not _QUESTION_ID_RE.match(question_id):
                raise ValueError(f"{path}: 質問の ID は S と 3 桁の数字で書く: {line}")
            if question_id in catalog.questions:
                raise ValueError(f"{path}: 質問の ID が重複している: {question_id}")
            template = _code(cells[4])
            if not template:
                raise ValueError(f"{path}: 型の ID がバックティック囲みでない: {line}")
            if cells[5] not in SCOPES:
                raise ValueError(f"{path}: 範囲は {' か '.join(SCOPES)} で書く: {line}")
            variants = tuple(
                v.strip() for v in cells[2].split(VARIANT_SEPARATOR) if v.strip()
            )
            catalog.questions[question_id] = Question(
                question_id,
                group,
                cells[1],
                variants,
                cells[3],
                template,
                cells[5],
                _yes(cells[6], path, line),
            )
    close_template()

    if not catalog.templates:
        raise ValueError(f"{path}: 型の表が見つからない")
    if not catalog.questions:
        raise ValueError(f"{path}: 質問の表が見つからない")
    for q in catalog.questions.values():
        if q.template not in catalog.templates:
            raise ValueError(
                f"{path}: {q.question_id} の型 {q.template} が定義されていない"
            )
    for c in catalog.checks.values():
        for template_id in c.templates:
            if template_id not in catalog.templates:
                raise ValueError(
                    f"{path}: 確かめる点 {c.key} の型 {template_id} が定義されていない"
                )
    for sc in catalog.self_checks.values():
        for template_id in sc.templates:
            if template_id not in catalog.templates:
                raise ValueError(
                    f"{path}: 自分で確かめる点 {sc.key} の型 {template_id} が定義されていない"
                )
    for item in catalog.checklist:
        for question_id in item.question_ids:
            if question_id not in catalog.questions:
                raise ValueError(
                    f"{path}: 最終チェックリスト「{item.label}」の質問 {question_id} が定義されていない"
                )
    return catalog


def load_style(path: str | None = None) -> list[StyleRule]:
    """spoken-style.md の言い換えの表を読み、StyleRule の配列を返す。表が崩れていれば ValueError を投げる。"""
    path = path or DEFAULT_STYLE_PATH
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    rules: list[StyleRule] = []
    inside = False
    header: list[str] | None = None
    for line in lines:
        if line.startswith("## "):
            inside = line.strip() == STYLE_HEADING
            header = None
            continue
        if not inside or not line.startswith("|"):
            if not line.startswith("|"):
                header = None
            continue
        cells = _split_row(line)
        if _is_separator(cells):
            continue
        if header is None:
            header = cells
            continue
        if len(cells) < 4:
            raise ValueError(f"{path}: 言い換えの表の列が足りない: {line}")
        pattern = _code(cells[2])
        if not pattern:
            raise ValueError(f"{path}: 照合の式がバックティック囲みでない: {line}")
        if cells[3] not in LEVELS:
            raise ValueError(f"{path}: 水準は {' か '.join(LEVELS)} で書く: {line}")
        try:
            compiled = re.compile(pattern)
        except re.error as e:
            raise ValueError(f"{path}: 照合の式を読めない（{e}）: {line}") from e
        rules.append(StyleRule(cells[0], cells[1], compiled, cells[3]))
    if not rules:
        raise ValueError(f"{path}: 「{STYLE_HEADING}」の表が見つからない")
    return rules
