# Posting check procedure

Turns one posting into the material the user needs to decide whether to apply: the posting's own terms, the company's official figures, the legally required items that are missing, and the match against the user's conditions.

## Principles

1. **One posting, one file.** Each posting gets a posting id `{company slug}-{YYYYMMDD}-{NN}` and its own `posting-check.json` under `companies/{slug}/postings/{posting id}/`. A second posting or a scout mail from the same company is a second file.
2. **Official sources only.** The posting page, the company's own site, EDINET and the IR pages (有価証券報告書), the MHLW list of published 労働基準関係法令違反 and しょくばらぼ. Every value carries the source URL, grade A, the point in time and a quotation. News, certification schemes, review sites and the gender-related disclosure figures are out of scope.
3. **Side by side, never merged.** The same figure from two sources (average tenure in the 有価証券報告書 and in しょくばらぼ) is kept as two entries.
4. **The researcher sees no personal information.** It receives the company name and the posting text or URL. The user's conditions, the match and the unknowns are written by the main session into `career-private/matches/`.
5. **Absence is a finding, never a verdict.** A legally required item the posting lacks is shown as 要確認. A figure no source states is `null` and listed in `unknowns`.
6. **Caveats travel with the figures.** The 有価証券報告書 average salary is the whole legal entity's average and never the posting's salary; the violation list keeps an entry for about one year; a statement from the company's own page is presented as a quotation from that page.


## Data layout

| Path | Contents | Written by |
|---|---|---|
| `companies/{slug}/postings/{posting id}/posting-check.json` | The posting and the company figures. `references/posting-check-format.md` | researcher agent, then the main session for しょくばらぼ |
| `career-private/matches/{posting id}.json` | Match per condition and the unknown fields. `references/matches-format.md` | main session |
| `career-private/company_index.json` | Name to slug. `references/company-index-format.md` | main session |

## Procedure

### Step 1 Intake and ids

1. Identify the posting: a result marked `considering: true` in a `job_search_results.json`, a URL, pasted text, or a scout mail. Record `source_type` (`search`, `url`, `text`, `scout`).
2. Resolve the company slug through "Company slug resolution" in SKILL.md (validate `company_index.json` first). Register a new company with its name and the posting's spelling as an alias.
3. Assign the posting id: the slug, today's date as `YYYYMMDD`, and the next two-digit number among `companies/{slug}/postings/` for that date (`01` when none exists). Create the directory.
4. When WebFetch cannot open the posting URL (Indeed, Green, login, dynamic rendering), read it in Chrome first (Step 3, item 2) and pass the text to the researcher as pasted text.

### Step 2 The researcher agent

Launch one `job-change-posting-researcher` (Agent tool). Pass:

- the company name as the posting spells it, and the posting URL or the posting text;
- the output path `{DATA_ROOT}/companies/{slug}/postings/{posting id}/posting-check.json`, the `posting_id`, the `company_slug`, the `source_type` and `source_url`, and `fetched_at`;
- `{SKILL_DIR}` (for `references/posting-check-format.md`, `references/field-catalog.md` and `references/evidence-grading.md`).

The agent splits the work into four questions (the posting's terms, the legally required items, the 有価証券報告書 figures, the violation list), spends at most eight tool calls per question, and writes the file with every "always write" field present. It returns `{"written": ..., "null_fields": [...]}`. On a harness without sub-agents, read `references/roles/posting-researcher.md` and perform the role in the main session.

### Step 3 しょくばらぼ and unreadable pages (Chrome)

1. Load the Chrome tools with one ToolSearch call (`select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__find,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__form_input,mcp__claude-in-chrome__tabs_close_mcp`), call `tabs_context_mcp`, and open a new tab.
2. For a posting page WebFetch could not open: navigate to the URL, read it with `get_page_text`, and keep the text for Step 2. Reading a site that refuses crawlers in the user's own browser is the user's decision under that site's terms; say so once per session.
3. しょくばらぼ (https://shokuba.mhlw.go.jp/): enter the legal entity name (from the posting check's `legal_entity_name`, or the company name) in the search form, open the company's page, and read three figures: 月平均所定外労働時間 (`monthly_overtime_h`), 有給休暇取得率 (`paid_leave_rate`), 平均勤続年数 (`avg_tenure_years`). Append each as a further entry of the `company` field (an array when the field already has a value), with the しょくばらぼ page URL, grade `A`, the year shown as `as_of` and the figure's wording as `quote`. When the company is absent from しょくばらぼ, add 「しょくばらぼに掲載なし」 to `open_questions`.
4. Close the tab. Validate:

```bash
python {SKILL_DIR}/scripts/validate_posting_check.py {DATA_ROOT}/companies/{slug}/postings/{posting id}/posting-check.json
```

Fix any ERROR and validate again before Step 4.

When Chrome is unavailable, skip items 1 to 3. Request the text of a posting page that WebFetch could not open from the user as pasted text. Add 「Chrome を使えなかったため、しょくばらぼの 3 項目は取得していない」 to `open_questions`. Then run the validation of item 4.

### Step 4 The match (main session)

1. Read `wishes.json` (validate it with `scripts/validate_wishes.py`). When it does not exist, skip this step, tell the user that the job search or the decision procedure creates the condition sheet, and write the match record the next time this posting is checked or when the decision skill starts.
2. For each active condition, compare its `field_id`, `operator` and `value` with the posting check's value of that field: `meets`, `not_meets`, or `unknown` when the value is `null`. A `custom` condition is `unknown` here. Write `note` as one sentence with the two values compared.
3. List in `unknowns` every field id whose value is `null` in every entry of `job` and `company`.
4. Write `career-private/matches/{posting id}.json` and validate:

```bash
python {SKILL_DIR}/scripts/validate_matches.py {DATA_ROOT}/career-private/matches/{posting id}.json --wishes {DATA_ROOT}/career-private/wishes.json --posting-check {DATA_ROOT}/companies/{slug}/postings/{posting id}/posting-check.json
```

### Step 5 Reply

Reply in Japanese, conclusion first. Three tables, built from the two files alone:

1. **求人情報:** the `job` fields with a value, in catalog order, each with its value and unit. The legally required items with `null` are listed as 要確認 under the table.
2. **企業情報:** the `company` fields with a value, one row per entry when a field has two or more sources, with the source name and the point in time. One line under the table: the 有価証券報告書 figures are the whole legal entity's averages, and a violation-list entry stays listed for about one year.
3. **希望条件との照合:** one row per condition: text, must/want, result, note. Then the `unknowns` as 未確認の項目.

End with the next step: another posting to check, or the decision procedure once two or more postings have a check. Never state whether the user should apply.

## Role execution and model

| Agent | Role prompt | model |
|---|---|---|
| `job-change-posting-researcher` | `references/roles/posting-researcher.md` | sonnet |

The procedure without sub-agents is `references/role-execution.md`.

## Scripts

| Script | Use |
|---|---|
| `scripts/validate_posting_check.py` | `{file} [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |
| `scripts/validate_matches.py` | `{file} --wishes {wishes.json} [--posting-check {file}] [--json]`. Exit 0 PASS, 1 FAIL |

Fictitious examples are under `assets/`.

## References

| File | Holds | Read at |
|---|---|---|
| `references/posting-check-format.md` | `posting-check.json`, the always-write lists, the validator | Steps 2 to 5 |
| `references/matches-format.md` | `matches/{posting id}.json` and its validator | Steps 4 and 5 |
| `{SKILL_DIR}/references/field-catalog.md` | Field ids, value shape, enumerations and labels | Every step |
| `{SKILL_DIR}/references/evidence-grading.md` | Grades and the limits of 有価証券報告書 figures | Step 5 |
| `{SKILL_DIR}/references/pii-boundary.md` | What the researcher may receive | Step 2 |
| `references/roles/posting-researcher.md` | The researcher's role prompt | Step 2 |
