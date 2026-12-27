# Company research procedure

Turns one company into a sourced report. The report first says what the company is. That covers its business, history, group and sites. It covers also the philosophy, the 行動指針 and the 求める人物像 it states. It then covers five points to read before applying:

- the work in the posted role
- overtime and pay as they are
- the latest results and risks
- the questions its interviews ask, as its own pages and interview reports state them
- the points to verify in the interview

The procedure follows research-team, with parallel collectors on a fixed tool budget and one writer. It is specialised to one company, so the sub-questions are fixed and the sources are graded A to D by `references/evidence-grading.md`. Scripts do the verification that research-team gives to agents. They check each quote against its cached page and each sentence against the passages it cites. The scripts are under `scripts/research_team/`.

## Principles

1. **One company, one run.** A run lives in `companies/{slug}/research/{YYYYMMDD}/`. A later run on the same company is a new directory; the reply names the earlier one.
2. **Every factual sentence cites evidence a script has checked.** `check.py` matches each quote against the cached page, and a sentence cites only items that passed. `verify_claims.py` then compares every cited sentence with the passages it cites.
3. **Grades A to D travel with every item, and C or D never asserts a fact.** A sentence that rests on a review site or hearsay names the source, the response count and the bias (`evidence-grading.md`, "How to write a statement based on C or D"). A statement from the company's own page is presented as a quotation from the company with the page as its source.
4. **Personal information stays out of every agent's input.** The lead and the collectors receive the company's public identity, the job title, the run directory and the posting checks under `companies/`. The brief leaves out every person and every condition of the user. The canonical definition is `references/pii-boundary.md`.
5. **Absence is a finding.** What no source states becomes a point to verify in the interview, never a guess.
6. **No verdict on applying.** The report states facts, their sources and their limits. Whether to apply, and how to weigh the findings, stays with the user (the decision procedure).

Out of scope: the gender pay gap, the share of women managers and the male childcare-leave rate; investment advice; the posting's own terms, which the posting check records.

## How to start

A company name alone starts the run. The main session does Step 1 and hands the run to a lead agent, and the lead launches the collectors.

| Harness | Step 1 | Steps 2 to 8 | Step 9 |
|---|---|---|---|
| Claude Code | main session | `job-change-research-lead` | the lead writes the reply text, and the main session relays it |
| A harness without sub-agents | main session | main session, as `references/role-execution.md` describes | main session |

From Step 2 on, this file addresses whoever runs the steps, which is the lead on Claude Code and the main session elsewhere.

After Step 1, launch `job-change-research-lead` once with `model: opus` and this prompt:

```text
Run the company research for one company, following your agent definition.

- Company: {company name as the request wrote it}
- Legal entity: {legal_entity_name of the latest posting check, or unknown}
- Job title: {job_title of the latest posting check, or unknown}
- Focus: {the user's focus, or none}
- As-of date: {AS_OF}
- Run directory: {RUN}
- Skill directory: {SKILL_DIR}
- Local materials: {posting-check.json paths, or none}
```

Tell the user in one line that the research has started and where the run directory is. The lead works in the background. Act on its final message as this table says:

| Final message of the lead | Action of the main session |
|---|---|
| the reply text of Step 9 | relay it as it stands and add the next step that Step 9 gives |
| `{"error": "the Agent tool is unavailable"}` | run Steps 2 to 9 itself and launch the collectors directly |
| `{"error": "the company is not identifiable", "candidates": [...]}` | show the candidates in one AskUserQuestion and launch the lead again on the same `{RUN}` with the chosen legal entity |
| the lead stopped before Step 9 | launch the lead again with the same prompt, and it continues at the first missing file |

The lead's completion also arrives twice, as its final message and as a completion notice. Relay the reply once, and answer the notice in one short line.

## Data layout

Everything below `{RUN}` = `{DATA_ROOT}/companies/{slug}/research/{YYYYMMDD}/` is written in English, except verbatim quotes and `report.ja.md`. `{SCRIPTS}` = `{SKILL_DIR}/scripts/research_team`.

| Path | Contents | Written by |
|---|---|---|
| `brief.md` | the identity, the decision, the sub-questions, the hypotheses, the local materials and the notes | lead |
| `collect/{SQ}_web.jsonl`, `collect/searches_{SQ}_web.jsonl` | one collector's evidence items and search log | collector |
| `pages/` | cached page texts (`fetch_page.py`) | collector |
| `evidence.jsonl`, `digests/{SQ}.md`, `gaps.json` | the merged items with their check, the passing items with context, the gaps | `check.py` |
| `outline.md`, `report.md` | the headings with their evidence ids, and the English report | lead |
| `verification.json` | the flags and the notes of the sentence check | `verify_claims.py` |
| `sources.md` | each cited source with its check result, the gaps, the search log | `report_check.py` |
| `report.ja.md` | the Japanese translation the reply quotes from | lead |

Every file in `{RUN}` is about the company, so the lead and the collectors read and write there.

## Procedure

Your context is the run's scarcest resource. Read the summaries the scripts print, the digests and the return lines of the agents. Leave raw pages, `evidence.jsonl` and `verification.json` to the scripts. Run each step's scripts in one Bash call and keep each command under 7,000 characters. While agents run, do the work that does not depend on them. When nothing is left, end the turn with one line on what is running, and go on when their notifications arrive.

The harness delivers each agent's completion twice, first as its report and then as a completion notice. A waiting runner therefore starts several turns while other agents of the wave still run. In such a turn, read the report if one arrived and end the turn with one line, without a tool call. Go on to the next step once every agent of the wave has reported.

### Step 1 Intake and ids (main session)

1. Identify the company: a name, a posting id, or a posting check already on disk. Resolve the slug through "Company slug resolution" in SKILL.md.
2. Collect the local materials, which are every `{DATA_ROOT}/companies/{slug}/postings/*/posting-check.json`. Take `legal_entity_name` and `job_title` from the latest one. When there is none, write `unknown` for both and go on without a question.
3. Take a focus from the request's own words (「特に残業を」「海外展開を」) and leave it as `none` when the request has no such words. A focus becomes SQ5. SQ6, on the interview, is part of every run, so a run without a focus has five sub-questions.
4. Get the as-of date with Bash and create `{RUN}`. Then launch the lead as the section How to start describes.

### Step 2 Identity and brief

Settle the company's identity first, with at most 3 tool calls, and skip a value that Step 1 or the launch instruction already gives. Take these four values from the company's 会社概要, or from EDINET for a listed company:

- the legal entity name
- the listing, with the securities code of a listed company
- the official domain
- the parent

When two or more companies fit the name and the launch instruction does not separate them, stop here. The lead returns the `the company is not identifiable` error with the candidates. In a main session that runs the steps itself, put the candidates to the user in one question.

Then write `{RUN}/brief.md`. Write every file of the run inside `{RUN}`.

```markdown
# Brief: {company name}

As of {YYYY-MM-DD}. Legal entity: {legal entity or unknown}. Job title: {job title or unknown}.

## Identity

- Legal entity: {registered name, or unknown}
- Listing: {listed, securities code NNNN | unlisted | unknown}
- Official domain: {domain, or unknown}
- Parent: {parent, none or unknown}

## Decision

The user decides whether to apply to {company name} for {job title, or "a role not yet chosen"}, and what to verify in the interview.

## Sub-questions

- SQ1: What is {company name}? Cover what each business segment sells and how the group and the parent came about since the founding. Cover also its sites and employee count, and the philosophy, the 行動指針 and the 求める人物像 it states.
- SQ2: What is the work in the posted role like at {company name}? Cover what the unit sells and to whom, and the tasks of the role. Cover also how heavy the workload is and how often people leave.
- SQ3: What do the official figures and the secondary sources say about overtime, pay, paid leave and tenure at {legal entity}?
- SQ4: What are the latest results and risks of {legal entity}? The results cover the revenue and profit trend and the 自己資本比率. The risks cover 事業等のリスク, restructuring, 行政処分 and lawsuits, and an entry in the MHLW violation list.
- SQ5: {the user's focus, when given}
- SQ6: What do the selection interviews of {company name} ask? Cover the selection steps and the points that the company's own pages say its interviews look at. Cover also the questions that interview reports on review sites state for mid-career hiring, with the stage, the job and the date of each report.

## Hypotheses

- H1: {what the posting or the company's page states, as the posting check quotes it}
- H2: {the opposing reading}

## Local materials

{the posting-check.json paths, or none}

## Notes

{defaults adopted, shortfalls found during the run}
```

### Step 3 Collect

Launch the five dedicated collectors in one message with `model: sonnet`, and launch the generic collector in the same message when SQ5 exists. The collectors then run in parallel.

| Sub-question | Agent |
|---|---|
| SQ1, the company | `job-change-company-profile-collector` |
| SQ2, the work in the posted role | `job-change-company-work-collector` |
| SQ3, overtime, pay, paid leave and tenure | `job-change-company-pay-collector` |
| SQ4, results and risks | `job-change-company-risk-collector` |
| SQ5, the user's focus | `job-change-company-collector` |
| SQ6, the questions of the interview | `job-change-company-interview-collector` |

Every collector gets this launch prompt, with the values of the brief's Identity section. A dedicated collector has its sub-question, its tool budget and its output paths in its own definition.

```text
Collect evidence for your sub-question, following your agent definition.

- Company: {company name}; legal entity: {legal entity or unknown}; job title: {job title or unknown}
- Listing: {listed, securities code NNNN | unlisted | unknown}; official domain: {domain or unknown}; parent: {parent, none or unknown}
- As-of date: {AS_OF}
- Run directory: {RUN}
- Scripts directory: {SCRIPTS}
- Local materials: {posting-check.json paths, or none}
```

The prompt of the generic collector adds its assignment after that block:

```text
<assignment>
- Sub-question SQ5: {text}
- Tool budget: 12
- Evidence path: {RUN}/collect/SQ5_web.jsonl
- Searches path: {RUN}/collect/searches_SQ5_web.jsonl
</assignment>
```

Wait for every collector. A collector that returns no files is relaunched once; after a second failure, record the sub-question as a gap in the brief's Notes.

When a collector's summary reports an identity value that differs from the brief, correct the Identity section of the brief before Step 5.

### Step 4 Check and outline

1. `python {SCRIPTS}/check.py --run-dir {RUN}`. Read its summary only.
2. Read `{RUN}/digests/SQ*.md`. Write `{RUN}/outline.md`: the Findings headings in order and, under each, the evidence ids it will use. Put opposing items under the heading they oppose.

### Step 5 Write the report

Write the report once with the Write tool to `{RUN}/draft.md`, then run `mv {RUN}/draft.md {RUN}/report.md && python {SCRIPTS}/report_check.py --run-dir {RUN}` and fix it to 0 failures.

```markdown
# {Company name}: company research

As of {YYYY-MM-DD}. Legal entity: {legal entity}. Job title: {job title}.

## Answer

{One sentence on what the company is, then 3-6 sentences on the work, overtime and pay, results and risks, and the questions of the interview, each fact with its ids [E3]. Then "Points to verify in the interview:" and a list derived from the gaps and the disagreements, with no ids.}

## Findings

### The company

### The work in the posted role

### Overtime, pay and leave

### Results and risks

### Questions asked in the interview

### {The user's focus, when SQ5 exists}

## Disagreements and limits

{Opposing evidence the Answer had to weigh; sub-questions with no passing evidence (gaps.json); figures quoted from the company's own pages and single-cluster figures; what the run could not reach.}

Sources, the gaps and the search log: `sources.md`.
```

Rules for the text:

- Every sentence that states a fact ends with the ids it rests on, `[E3]` or `[E3, E7]`. Write each cited sentence from the quote and its context in the digest; the item's claim line points to the passage and is never the source of the wording.
- Cite only items in the digests. Cite a `warn` item only where no `pass` item says the same.
- A sentence resting on a C or D item names the source, the response count and the bias, as `evidence-grading.md` prescribes; it never asserts the fact. A sentence resting on the company's own page quotes the page and cites it.
- Keep the source's scope words and conditions, and name the legal entity, the period and the population a figure holds for. The 有価証券報告書 average salary is the whole legal entity's average; the violation list keeps an entry for about one year.
- Where passing items disagree, present both values and why they differ (definition, period, population).
- The report's own reading goes in a sentence of its own after the facts it rests on, worded as the report's reading, with no ids. The interview points are such readings.
- Write every date as `YYYY-MM-DD` or `YYYY-MM` and every count in Arabic digits, so the translation carries the same numbers.
- Write each figure with the digits of the passage. Rounding a figure and converting its unit are the two changes allowed, as in 7,234,567円 written as 7.2 million yen. A count or a difference that the report works out itself stays out of a cited sentence.
- In a sentence that rests on C or D items alone, state the publisher or call the source reviews, and give the response count in digits. Close the sentence with the limit, using the word bias or self-selected.
- Under Questions asked in the interview, a question from interview reports is stated as reported, with the number of reports, their date range and the limit, and never as what the company will ask. The selection steps and the points the company's pages state are quotations from the company.

### Step 6 Verify

Run `python {SCRIPTS}/verify_claims.py --run-dir {RUN}`. The script compares every cited sentence of the report with the passages it cites, which are each quote with the page text around it. It also compares the numbers of the other sentences with the cited sentences. It prints one flag per finding. A second run on an unchanged report prints the same flags.

| Flag | The script found | Fix |
|---|---|---|
| `number` | a number of a cited sentence that the cited passages lack. A number equal to the count of cited items passes where the sentence rests on C or D items alone | write the figure with the digits the passage shows, or cite the item that states it. Take out a count the report made itself |
| `hedge` | a sentence resting on C or D items alone, with an element of the hedged form missing | add the element the flag lists |
| `wording` | a scope term such as largest or always, or a term of direction or cause, that the cited passages lack | drop the term, or state what the passage states |
| `uncited` | a number in a sentence without ids, under the Answer or the Findings, that the cited sentences lack | cite the item that states the figure, or take the figure out |
| `opposing` | a passing item with stance `opposes` that the report cites nowhere | state it beside the point it opposes, or under Disagreements and limits |

A `note` line reports a sub-question whose collector did not log a search for opposing evidence.

### Step 7 Patch and check

1. Edit each flagged sentence, one Edit per sentence, as the table of Step 6 says. Leave every other sentence as it is.
2. After the edits, run `python {SCRIPTS}/verify_claims.py --run-dir {RUN}; python {SCRIPTS}/report_check.py --run-dir {RUN}` in one Bash call, then fix what the two scripts print and run them again for at most two rounds.
3. List each flag that remains after the second round under Disagreements and limits, and each note with it.

### Step 8 Translate

Translate `report.md` in one pass with the Write tool into `{RUN}/draft.ja.md`: keep every heading, every marker `[E..]` in place and every number in Arabic digits exactly as in English (no 万, no kanji numerals, dates stay `YYYY-MM-DD`); keep verbatim quotes and proper names as they are; write in the register of a Japanese business report, with the terms the posting check uses. Then `mv {RUN}/draft.ja.md {RUN}/report.ja.md && python {SCRIPTS}/report_check.py --run-dir {RUN} --translation {RUN}/report.ja.md` and fix each mismatch.

### Step 9 Reply

Write the reply text in Japanese, from `report.ja.md` alone, conclusion first. The lead returns this text as its final message, and the main session relays it.

1. **結論:** the Answer's sentences on what the company is and on the work, overtime and pay, results and risks, and the questions of the interview, with their ids.
2. **面接で確かめる点:** the list from the Answer.
3. **異論と限界:** the opposing evidence and the gaps, in up to five lines.
4. **検証:** the sentences checked and the flags left, from the last run of `verify_claims.py`. Add one line on the grades used, with the count of cited items per grade from `sources.md`.
5. The paths of `report.ja.md`, `report.md`, `sources.md` and `brief.md`.

Never state whether the user should apply. Put a step that was skipped, or an agent that did not return, under 異論と限界. The main session ends the reply with the next step, which is the posting check for a posting of this company, or the decision procedure once two or more companies have a check.

## Role execution and model

| Agent | Role prompt | model |
|---|---|---|
| `job-change-research-lead` | `references/roles/research-lead.md` | opus |
| `job-change-company-profile-collector` | `references/roles/company-profile-collector.md` | sonnet |
| `job-change-company-work-collector` | `references/roles/company-work-collector.md` | sonnet |
| `job-change-company-pay-collector` | `references/roles/company-pay-collector.md` | sonnet |
| `job-change-company-risk-collector` | `references/roles/company-risk-collector.md` | sonnet |
| `job-change-company-collector` | `references/roles/company-collector.md` | sonnet |
| `job-change-company-interview-collector` | `references/roles/company-interview-collector.md` | sonnet |

The lead writes the brief and the report and rewrites what the script flags, so it runs on opus. A collector searches within a budget and `check.py` checks each item it writes, so it runs on sonnet. The form of an agent's name under a plugin install and the procedure without sub-agents are in `references/role-execution.md`.

## Scripts

All are under `{SCRIPTS}`, which is `scripts/research_team/`. `verify_claims.py` was written for this skill, and the others are copies from research-team (`NOTICE-research-team.md` beside them). They use the standard library, and `fetch_page.py` reads PDFs when `pypdf` is installed.

| Script | Use |
|---|---|
| `triage_sources.py` | `--prefix {SQ} {urls} --json`, with `--official-domain DOMAIN` as a repeatable option. Orders candidate URLs, one per publisher, and keeps every URL of an official domain with the grade hint A. Exit 0 something to fetch, 1 nothing |
| `fetch_page.py` | `--run-dir {RUN} {urls} --json`. Caches page text in `pages/`. It fetches `http` and `https` URLs of public hosts, and reads a local file from inside `companies/{slug}/`. Exit 0 all cached, 1 some failed |
| `check.py` | `--run-dir {RUN}`, with `--lint FILE` or `--only SQn` as an option. Lints items, merges them into `evidence.jsonl`, writes the digests and `gaps.json`. Exit 0 done, 1 failing items (`--lint`), 2 usage |
| `verify_claims.py` | `--run-dir {RUN}`. Compares each cited sentence with the passages it cites and writes `verification.json`. Exit 0 with zero flags, 1 with flags, 2 usage |
| `report_check.py` | `--run-dir {RUN} [--translation FILE]`. Checks the headings and the markers, and writes `sources.md`. Exit 0 pass, 1 failures, 2 usage |

| Situation | Action |
|---|---|
| WebSearch returns a budget-exceeded string | record it in the brief's Notes; raise `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` next time |
| A script exits 2 | read its message, fix the input, re-run once |
| `report_check.py` still fails after two fixes | deliver with the failure stated under Disagreements and limits |
| The run stopped early | continue at the first missing file, in this order: `brief.md` → the collect files → `evidence.jsonl` → `outline.md` → `report.md` → `verification.json` → `report.ja.md` |
| The lead cannot launch agents, or cannot tell which company the name means | the lead returns the JSON error, and the main session acts as the table in How to start says |

## References

| File | Holds | Read at |
|---|---|---|
| `references/evidence-grading.md` | Grades A to D, the hedged form for C and D, the limits of A | Steps 5 and 9 |
| `references/pii-boundary.md` | What the lead and the collectors may receive | How to start, Step 3 |
| `references/company-index-format.md` | The slug | Step 1 |
| `references/posting-check-format.md` | `legal_entity_name`, `job_title` and the figures the collectors read as local material | Step 1 |
| `references/roles/research-lead.md` | The role prompt of the lead | How to start |
| `references/roles/company-profile-collector.md`, `company-work-collector.md`, `company-pay-collector.md`, `company-risk-collector.md`, `company-interview-collector.md`, `company-collector.md` | The role prompts of the collectors | Step 3 |
