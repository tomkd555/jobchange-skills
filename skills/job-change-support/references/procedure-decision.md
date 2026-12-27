# Decision procedure

Runs in the main session only, with no agent, so nothing personal reaches a web tool. It writes options out, asks about trade-offs and shows the arithmetic; the user decides.

## Principles

1. **Write out, then compare.** The steps follow the counselling components with an effect size behind them (writing out each option, individual feedback, attention to what blocks action) and the pre-screening, in-depth exploration and choice sequence of the PIC model.
2. **The user's conditions are the rows.** No fixed scoring table. The items come from the active conditions in `wishes.json` and from the posting-check fields on which the candidates differ. A field on which an offer departs from its posting is an item as well.
3. **Weights come from the candidates' spread.** Swing weighting asks which item the user would move from worst to best first, so the weights reflect the differences on the table. One level of items only; splitting an item inflates its weight.
4. **Never one ranking.** Weighting methods disagree, so five views are shown together and the user reads them.
5. **Record the reasons and the compromises.** A decision made on written grounds leaves less regret, and the follow-up slots show later which compromise mattered.
6. **No lecture on method, no verdict.** A bias note is one sentence, only where it applies: salary anchoring, the focusing illusion on one condition, deadline pressure.


## Data layout

| Path | Contents |
|---|---|
| `career-private/wishes.json` | The conditions, including work values. `{SKILL_DIR}/references/wishes-format.md` |
| `career-private/matches/{posting id}.json` | Match per condition for each candidate |
| `companies/{slug}/postings/{posting id}/posting-check.json` | The candidates' values |
| `career-private/decisions/{decision id}.json` | The record of one comparison. `references/decision-format.md` |

## Part 1 Work values (before the first comparison)

1. **Start.** When `wishes.json` does not exist, go to item 2 without asking. When it exists, show its active conditions in one table (text, must/want) and ask once whether to update them. When the user keeps them, go to Part 2.
2. **The list.** Show the twelve work values of `references/work-values.md` in four AskUserQuestion calls, one multi-select question each, three values and 該当なし per call, Japanese labels. The user picks any number.
3. **Free input.** Ask once, in one plain sentence, for anything the user values that the list lacks. Not a tool call.
4. **Must or want.** For each chosen and written item, one AskUserQuestion call naming the item: 「{item} は必須ですか、希望ですか」, options 必須／希望.
5. **How to judge.** For each item, propose one sentence saying what to look at in a posting check (`how_to_judge`) in a plain message; the user corrects it.
6. **Record.** Append each item to `wishes.json` as a condition with `kind: "value"` (or `"other"` for free input), `field_id: "custom"`, `source` the work-value id or `user`, `level`, `how_to_judge`, and one `history` entry. Validate with `python {SKILL_DIR}/scripts/validate_wishes.py`.

Every question text is a complete Japanese sentence with a concrete example. Each question holds one decision. Before a call, run the check in `references/question-protocol.md`. A value already active in `wishes.json` is not offered again. An item answered in this conversation is not asked again.

## Part 2 The comparison

### Step 0 Candidates and ids

1. Take the two to five postings the request names. A posting without a posting check gets one first (`references/procedure-posting-check.md`).
2. Each candidate needs a match record with one element per active condition of `wishes.json` (`references/matches-format.md`). Write `matches/{posting id}.json` by Step 4 of the posting check for a candidate that has none. Write it again for a candidate whose record lacks a condition that Part 1 added.
3. The decision id is `{YYYYMMDD}-{subject slug}` (`references/decision-format.md`), with today's date.

### Step 1 Confirm the levels

For each active condition whose `level` the user has not set in this or an earlier session, ask must or want, one AskUserQuestion call per condition with the condition's `text` in the question. Conditions set in the job search or Part 1 are not asked again.

### Step 2 Filter by the required conditions

Read each candidate's `matches/{posting id}.json`. A candidate with `not_meets` on a `must` condition leaves the table; say which condition. A candidate with `unknown` stays, marked 不明. Fix the candidates here; none is added later.

An offered term that the user has stated for the field of a `must` condition takes the place of the posting's value in this judgement. The rules of `references/matches-format.md` apply to it. The reply states the condition, the value of the posting and the offered term. The match record keeps the judgement of the posting.

### Step 3 Build the items

- One row per active condition (`condition_id`, with its `field_id`).
- One row per posting-check field that has a value for at least one candidate and differing values among the candidates. The row has a `field_id` and no `condition_id`.
- One row per posting-check field on which an offer stated by the user departs from its posting. The row has a `field_id` and no `condition_id`. A term the posting leaves `null` counts as a departure. An offered salary or place of work enters the table this way even when the postings agree on it.
- A field gets one row. A field with a condition keeps the row of that condition.
- The remaining fields, equal across all candidates or `null` for all, are left out.
- A field `null` for some candidates keeps the row. The cell shows the offered term where the offer states one. Without one it shows 不明 and goes into Step 7.

### Step 4 Values

For a numeric row, take each candidate's value from its posting check (the first entry when a field has two or more sources; say which). For a `custom` row and for a non-numeric field, show the candidates' relevant posting-check passages next to the `how_to_judge` sentence and ask the user, in a plain message, to rate each candidate 1 to 5 (five values do not fit one AskUserQuestion). Write `values` or `ratings` into the decision record.

The user may have stated the terms of an offer. In that case the offered term takes the place of the posting's value for that candidate:

- **Numeric field.** Write the offered value into `values` in the unit of the catalog. A salary is an integer in yen per year. One offered annual amount is the value of both `salary_min` and `salary_max`. When the offer gives a monthly salary alone, ask for the annual amount in a plain message.
- **Field of another type, such as the place of work.** `values` stays `null`. Show the offered term beside the wording of the posting in the rating message. Write the user's rating into `ratings`.
- **Mark.** 「（内定の条件）」 follows each offered term in the rating message and in the item table of Step 6. An example is 「720 万円（内定の条件）」. The reply alone shows the mark. The decision record holds the value or the rating.
- **Boundary.** The offer notice and its terms are personal information and stay in the main session. The decision record is the one file that takes a value from them. They go to no agent, and this includes the posting researcher of Step 0. Nothing of them is written under `companies/`. The posting check keeps the values of the posting.

### Step 5 Weights (swing weighting)

Ask, one AskUserQuestion call per round with the remaining items as options (a plain message when more than four remain): 「すべての項目が候補の中で最も低い値だとして、1 つだけ最も高い値に変えられるならどの項目ですか」. Remove the answer and repeat until one item remains; the questions number one less than the items. Then ask for 0 to 100 points per item with the first at 100. Record `swing_order` and `swing_points`. When an earlier decision record has the same `field_id` or `condition_id`, propose its points as the default and ask only about new items.

### Step 6 Compute and show

```bash
python {SKILL_DIR}/scripts/validate_decision.py {DATA_ROOT}/career-private/decisions/{decision id}.json --fill --wishes {DATA_ROOT}/career-private/wishes.json
```

Show one table with all five views side by side:

- the swing ranking
- the rank-order centroid ranking
- the equal-weight ranking
- the want-count ranking
- whether the first place changes when any one weight moves ±20% (`sensitivity.top_changes`, with the items that flip it)

Show the weights next to the items. Then show the item table. Its rows are items and its columns are candidates. The cells give the value with unit or 不明. A rated cell shows the rating, with the offered term where there is one. The mark of Step 4 follows each offered term. A table with a mark has this line below it: 「（内定の条件）」と付けた値は、内定で提示された条件です。

### Step 7 Check the preferred candidate

Ask which candidate the user leans to, in one AskUserQuestion call with the candidates as options. With five candidates the question text gives the fifth as the answer to enter through Other. For that candidate show these tables:

- the conditions it does not meet. A condition that Step 2 judged on an offered term enters this table by that judgement
- the items on which it is last among the candidates
- its unknown items

Add the one-sentence bias note where it applies.

### Step 8 Record

Write `chosen`, `decisive_fields` (the items the user names as deciding) and `compromised_fields` (the items from Step 7's first two tables), keep `follow_up` empty, run the validator without `--fill` and with `--wishes`, and append the decision id to `wishes.json`'s `used_in`. Tell the user the file path and that the follow-up slots are for 3 か月後 and 1 年後.

## Reply rules

- Conclusion first; the five rankings before any explanation.
- Never say which candidate to take. Never collapse the five views into one score.
- 不明 stays 不明. The absence of a figure is never 0 and never a point against.

## Scripts

| Script | Use |
|---|---|
| `scripts/validate_decision.py` | `{file} [--wishes {wishes.json}] [--json]` validates; `--fill` computes scaled values, weights, scores, rankings and sensitivity in place. Exit 0 PASS, 1 FAIL |

A fictitious example is `assets/decision_example.json`.

## References

| File | Holds | Read at |
|---|---|---|
| `references/decision-format.md` | The record, the derived values and the validator | Steps 4 to 8 |
| `references/work-values.md` | The twelve work values with ids, Japanese labels and the O*NET mapping | Part 1 |
| `{SKILL_DIR}/references/question-protocol.md` | One question per AskUserQuestion call and the check before asking | Every question to the user |
| `{SKILL_DIR}/references/wishes-format.md` | `wishes.json` | Part 1, Step 1 |
| `{SKILL_DIR}/references/field-catalog.md` | Field ids, directions, labels | Steps 3 and 4 |
