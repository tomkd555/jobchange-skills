#!/usr/bin/env python3
"""verify_claims.py - compare every sentence of report.md with the passages it cites.

Written for the company research of job-change-support (Step 6). Standard library only, no
network. The same input gives the same flags.

Example:
    python verify_claims.py --run-dir companies/sample-shoji/research/20261207

A usable item is an evidence id a sentence cites that evidence.jsonl holds with check status
pass or warn. The passages of a sentence are, for each usable item, the quote with the 400
characters of the cached page on each side (the quote alone when the page is missing), the
item's date and its title. Text is compared after NFKC normalisation.

Flags (one per sentence and rule):
    number    a number of a cited sentence has no counterpart in its passages or in the
              report's "As of" date. A number followed by 兆, 億, 千万, 百万, 万, 千, 割,
              trillion, billion, million or thousand also counts with its scaled value,
              adjacent Japanese parts add up (1億2,345万 is 123,450,000), and a 令和, 平成 or
              昭和 year also counts as its Western year. A sentence value agrees with a passage
              value that rounds to it, or is cut off to it, at the last digit the sentence
              writes. A digit glued to a letter (GPT-4, H100) belongs to a name and is skipped.
    hedge     a sentence whose usable items are all grade C or D lacks the source (a word of
              a cited publisher, or one of SOURCE_WORDS), the count (a digit, "one" or
              "single") or the limit (one of LIMIT_WORDS)
    wording   a term of one of the WORDING groups has no counterpart of the same group in
              the passages
    uncited   a sentence without a marker, under "## Answer" or "## Findings", holds a number
              that no cited sentence of the report states
    opposing  an item with stance opposes and status pass or warn is cited nowhere
Notes (the exit code ignores them): a sub-question whose search log holds no row with purpose
disconfirm.

Writes verification.json: {"checked": cited sentences, "flags": [{"rule", "sentence", "ids",
"detail"}], "notes": [...]}. Prints at most 40 flags, the notes and a summary line.

Exit codes: 0 = no flag / 1 = at least one flag / 2 = usage or I/O error
"""

import argparse
import glob
import json
import os
import re
import sys
import unicodedata
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402
import citation_verifier as cv
import report_check as rc  # noqa: E402

MAX_FLAGS = 40
SCALE = {
    "兆": Decimal(10) ** 12,
    "億": Decimal(10) ** 8,
    "千万": Decimal(10) ** 7,
    "百万": Decimal(10) ** 6,
    "万": Decimal(10) ** 4,
    "千": Decimal(10) ** 3,
    "割": Decimal(10),
    "trillion": Decimal(10) ** 12,
    "billion": Decimal(10) ** 9,
    "million": Decimal(10) ** 6,
    "thousand": Decimal(10) ** 3,
}
COMPOUND = ("兆", "億", "万")  # a unit whose number the next adjacent number adds to
NUM_RE = re.compile(
    r"(?<![A-Za-z\d.])(?<![A-Za-z]-)(\d+(?:,\d{3})*(?:\.\d+)?)"
    r"(?:\s?(trillion|billion|million|thousand)\b|(兆|億|千万|百万|万|千|割))?",
    re.I,
)
ERAS = {"令和": 2018, "平成": 1988, "昭和": 1925}
ERA_RE = re.compile(r"(令和|平成|昭和)\s?(元|\d+)")
AS_OF_RE = re.compile(r"As of (\d{4}-\d{2}-\d{2})")

SOURCE_WORDS = re.compile(
    r"\b(?:reviews?|reviewers?|posts?|blogs?|forums?|social media)\b|口コミ|体験記"
)
LIMIT_WORDS = re.compile(
    r"\b(?:bias(?:es|ed)?|self-select(?:ed|ion|ing)?|skew(?:s|ed|ing)?|represent(?:s|ed)?"
    r"|unrepresentative|not representative"
    r"|hearsay|unverified|unconfirmed|anecdot(?:e|es|al)|sampl(?:e|es|ed|ing))\b"
)
# 36協定 and 5G are names; a scale word after a number is a unit
TERM_NUMBER_RE = re.compile(
    r"\d+(?:[.,]\d+)*(?=協定|(?!trillion|billion|million|thousand)[A-Za-z])",
    re.IGNORECASE,
)
# 2025.03.31 and 2025.03, which NUM_RE would read as one decimal number
DOTTED_DATE_RE = re.compile(
    r"(?<![\d.])((?:19|20)\d\d)\.(?:(\d\d?)\.(\d\d?)|(0[1-9]|1[0-2]))(?!\.?\d)"
)
MONTHS = (
    "jan",
    "feb",
    "mar",
    "apr",
    "may",
    "jun",
    "jul",
    "aug",
    "sep",
    "oct",
    "nov",
    "dec",
)
MONTH_RE = re.compile(
    r"\b(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?"
    r"|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\b\.?\s+"
    r"(?:\d{1,2}(?:st|nd|rd|th)?,?\s+)?(?=\d{4}\b)"
)
COUNT_RE = re.compile(r"\d|\b(?:one|single)\b", re.I)
# (group, the terms looked for in the sentence, their counterparts in the passages)
WORDING = tuple(
    (name, re.compile(sentence, re.I), re.compile(passage, re.I))
    for name, sentence, passage in (
        (
            "superlative",
            r"\b(?:largest|biggest|highest|lowest|smallest|fastest|number one|market leader|top share)\b|\bNo\. ?1\b",
            r"最大|最高|最低|最小|最多|最少|最速|首位|トップ|1位|一位|No\. ?1|ナンバーワン|最大手"
            r"|\b(?:largest|biggest|highest|lowest|smallest|fastest|leader|leading|top)\b",
        ),
        (
            "exclusive",
            r"\b(?:the only|sole|solely|exclusively)\b",
            r"のみ|だけ|唯一|限り|限定|専ら|単独|\b(?:only|sole|solely|exclusive\w*)\b",
        ),
        (
            "absolute",
            r"\b(?:always|never|without exception|entirely|completely)\b",
            r"常に|必ず|一切|すべて|全て|全員|全社員|全従業員|完全|皆無|例外なく"
            r"|\b(?:always|never|all|every|entire\w*|complete\w*)\b",
        ),
        (
            "majority",
            r"\b(?:most of|the majority|mostly|mainly|primarily)\b",
            r"大半|過半|ほとんど|大部分|多く|主に|主として|中心|主力|\b(?:most|majority|main\w*|primar\w*)\b",
        ),
        (
            "increase",
            r"\b(?:rose|risen|increased|grew|grown|improved|expanded)\b",
            r"増|上昇|伸|拡大|成長|改善|向上|上回|プラス|黒字"
            r"|\b(?:increas\w*|grew|grow\w*|rose|ris\w*|improv\w*|expand\w*)\b",
        ),
        (
            "decrease",
            r"\b(?:fell|fallen|declined|decreased|dropped|shrank|worsened|deteriorated)\b",
            r"減|低下|下落|縮小|悪化|下回|マイナス|赤字|損失|△|▲"
            r"|\b(?:decreas\w*|declin\w*|fell|fall\w*|drop\w*|shr[au]nk|worsen\w*|deteriorat\w*)\b",
        ),
        (
            "causal",
            r"\b(?:because|due to|owing to|as a result|led to|leading to|caused|resulted in|thanks to"
            r"|therefore|thereby)\b",
            r"ため|により|によって|による|に伴|結果|影響|起因|要因|背景|受け|ので|ことから"
            r"|\b(?:because|due|result\w*|caus\w*|led|owing|thanks)\b",
        ),
    )
)


def nfkc(text):
    return unicodedata.normalize("NFKC", text or "")


def numbers(text):
    """[(the number as written, [(value, step)])] for every number of an NFKC text.

    step is one unit of the last digit written. A number with a unit has two candidates, the
    bare value and the scaled one; a compound such as 1億2,345万 is one number with its total.
    """
    out, prev_end, prev_unit = [], None, None
    for m in NUM_RE.finditer(text):
        digits = m.group(1).replace(",", "")
        value = Decimal(digits)
        step = Decimal(1).scaleb(-len(digits.partition(".")[2]))
        unit = (m.group(2) or m.group(3) or "").lower()
        cands = [(value, step)]
        if unit:
            cands.append((value * SCALE[unit], step * SCALE[unit]))
        if out and prev_unit in COMPOUND and m.start() == prev_end:
            shown, before = out.pop()
            out.append(
                (shown + m.group(0), [(before[-1][0] + cands[-1][0], cands[-1][1])])
            )
        else:
            out.append((m.group(0), cands))
        prev_end, prev_unit = m.end(), unit
    return out


def values_of(text):
    """Every value an NFKC text states: its numbers, scaled and compound, its dates and era years."""
    text = re.sub(
        r"(?<![A-Za-z])(No|NO)\.(?=\d)", r"\1. ", text
    )  # No.1 states 1, which NUM_RE skips after a period
    found = [v for _, cands in numbers(text) for v, _ in cands]
    found += [
        Decimal(ERAS[era] + (1 if n == "元" else int(n)))
        for era, n in ERA_RE.findall(text)
    ]
    found += [
        Decimal(part) for date in DOTTED_DATE_RE.findall(text) for part in date if part
    ]
    found += [
        Decimal(MONTHS.index(name[:3].lower()) + 1) for name in MONTH_RE.findall(text)
    ]
    return found


def agrees(value, step, found):
    """Is value the found number rounded, or cut off, at the digit that step stands for?"""
    return abs(found - value) * 2 <= step or 0 <= abs(found) - abs(value) < step


def missing_numbers(sentence, values, count=None):
    """The numbers of an NFKC sentence that agree with none of the values.

    A number without a unit that equals count, the number of items cited, is not missing.
    """
    return [
        shown
        for shown, cands in numbers(sentence)
        if not (len(cands) == 1 and cands[0][0] == count)
        and not any(agrees(v, step, p) for v, step in cands for p in values)
    ]


def passage(run_dir, item):
    """The text a sentence citing the item may draw on: quote with page context, date, title."""
    text = check.page_text(run_dir, item["url"])
    body = check.context_of(text, item["quote"]) if text else item["quote"]
    return nfkc(f"{body} {item.get('date', '')} {item.get('title', '')}")


def hedge_gaps(sentence, items):
    """The hedge elements an NFKC sentence resting on the given C or D items lacks."""
    low = sentence.casefold()
    names = [
        t
        for it in items
        for t in re.findall(r"[^\W_]+", nfkc(it.get("publisher")).casefold())
        if len(t) >= 4 or (len(t) >= 2 and not t.isascii())
    ]
    gaps = []
    if not (any(w in low for w in names) or SOURCE_WORDS.search(low)):
        gaps.append("the source")
    if not COUNT_RE.search(sentence):
        gaps.append("the count")
    if not LIMIT_WORDS.search(low):
        gaps.append("the limit from bias")
    return gaps


def verify(run_dir):
    """Return {"checked", "flags", "notes"} for the run directory."""
    report = cv.read_text(os.path.join(run_dir, "report.md"))
    evidence = {
        e["id"]: e for e in rc.read_jsonl(os.path.join(run_dir, "evidence.jsonl"))
    }
    usable = {
        i
        for i, e in evidence.items()
        if e.get("check", {}).get("status") in ("pass", "warn")
    }
    as_of = AS_OF_RE.search(report)
    as_of_values = values_of(as_of.group(1)) if as_of else []
    passages = {}

    flags, checked, stated, uncited = [], 0, list(as_of_values), []
    for section, sentence in rc.report_sentences(report):
        plain = rc.MARKER_RE.sub("", nfkc(sentence))
        ids = [i for i in dict.fromkeys(rc.marker_ids(sentence)) if i in usable]
        if not ids:
            if not rc.marker_ids(sentence) and section in ("## Answer", "## Findings"):
                uncited.append((sentence, plain))
            continue
        checked += 1
        stated += values_of(plain)
        for i in ids:
            if i not in passages:
                passages[i] = passage(run_dir, evidence[i])
        text = " ".join(passages[i] for i in ids)
        where = "the passages of " + ", ".join(ids)
        weak = all(evidence[i]["grade"] in ("C", "D") for i in ids)
        # such a sentence has to give the response count, which no single passage states
        absent = missing_numbers(
            plain, values_of(text) + as_of_values, len(ids) if weak else None
        )
        if absent:
            flags.append(
                {
                    "rule": "number",
                    "sentence": sentence,
                    "ids": ids,
                    "detail": f"{', '.join(absent)}: no counterpart in {where}",
                }
            )
        if weak:
            gaps = hedge_gaps(plain, [evidence[i] for i in ids])
            if gaps:
                flags.append(
                    {
                        "rule": "hedge",
                        "sentence": sentence,
                        "ids": ids,
                        "detail": f"rests on grade C or D items alone and lacks {', '.join(gaps)}",
                    }
                )
        terms = [
            f"{m.group(0)} ({name})"
            for name, in_sentence, in_passage in WORDING
            for m in [in_sentence.search(plain)]
            if m and not in_passage.search(text)
        ]
        if terms:
            flags.append(
                {
                    "rule": "wording",
                    "sentence": sentence,
                    "ids": ids,
                    "detail": f"{', '.join(terms)}: no counterpart in {where}",
                }
            )

    for sentence, plain in uncited:
        absent = missing_numbers(TERM_NUMBER_RE.sub("", plain), stated)
        if absent:
            flags.append(
                {
                    "rule": "uncited",
                    "sentence": sentence,
                    "ids": [],
                    "detail": f"{', '.join(absent)}: stated by no cited sentence",
                }
            )

    cited_ids = set(rc.marker_ids(report))
    for i in sorted(usable - cited_ids, key=lambda x: int(x[1:])):
        e = evidence[i]
        if e.get("stance") == "opposes":
            flags.append(
                {
                    "rule": "opposing",
                    "sentence": "",
                    "ids": [i],
                    "detail": f"{i} ({e.get('sq')}, grade {e.get('grade')}, {e.get('publisher')}) "
                    "opposes and is cited nowhere",
                }
            )

    notes = []
    collect = os.path.join(glob.escape(run_dir), "collect")
    sqs = {
        m.group(1)
        for p in glob.glob(os.path.join(collect, "*SQ*_*.jsonl"))
        for m in [re.match(r"(?:searches_)?(SQ\d+)_", os.path.basename(p))]
        if m
    }
    for sq in sorted(sqs, key=lambda x: int(x[2:])):
        rows = [
            r
            for p in glob.glob(os.path.join(collect, f"searches_{sq}_*.jsonl"))
            for r in rc.read_searches(p)
        ]
        if not any(r.get("purpose") == "disconfirm" for r in rows):
            notes.append(f"{sq}: the search log holds no disconfirm search")
    return {"checked": checked, "flags": flags, "notes": notes}


def main(argv=None):
    rc._configure_stdout()
    ap = argparse.ArgumentParser(
        description="Compare the sentences of report.md with the passages they cite."
    )
    ap.add_argument("--run-dir", required=True)
    args = ap.parse_args(argv)
    try:
        result = verify(args.run_dir)
        with open(
            os.path.join(args.run_dir, "verification.json"), "w", encoding="utf-8"
        ) as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    flags, notes = result["flags"], result["notes"]
    for flag in flags[:MAX_FLAGS]:
        print(f"{flag['rule']}: {flag['detail']}")
        if flag["sentence"]:
            print(f"  sentence: {flag['sentence']}")
    if len(flags) > MAX_FLAGS:
        print(f"... and {len(flags) - MAX_FLAGS} more flags (see verification.json)")
    for note in notes:
        print(f"note: {note}")
    print(
        f"{result['checked']} cited sentences checked; flags {len(flags)}, notes {len(notes)}; "
        "verification.json written"
    )
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
