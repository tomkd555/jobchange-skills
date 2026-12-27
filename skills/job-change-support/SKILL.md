---
name: job-change-support
description: >-
  Support for a mid-career job change in Japan, in ten procedures that share one configuration,
  one field catalog and one set of validators. The job search finds postings from a one-line wish
  with one searcher agent and the user's Chrome. The posting check records one posting and the
  official figures of its company, then matches it against the user's conditions. The company
  research starts from a company name alone and writes a sourced report on what the company is,
  the work, overtime and pay, results and risks, and the questions its interviews ask. A lead agent runs it with parallel
  collectors, and scripts check each quote and each cited sentence against the source pages.
  The decision compares two to five postings or offers with swing weighting and records the
  decision. The application document procedure rewrites the user's own 自己PR and 職務要約 for one
  posting, and a script reports each figure and each name that the user's text lacks. The episode
  organisation reads the user's 履歴書 and 職務経歴書 as an outline, takes stock of each job by
  listing the pieces of work the user did in it one line each, the work the documents leave out
  included, and stores one piece of work at a time in STAR order, from one account and five
  questions at most. The episode deep dive asks a stored episode the follow-up questions of an interviewer
  in rounds of five questions at most, and the user can stop after any round. The answer scripts
  cover one standard interview question at a time (自己紹介, 転職理由,
  志望動機, 自己PR, 長所と短所, キャリアプラン, 希望年収, 逆質問 and the other questions of the catalog). They draft
  the answer from the user's documents, records and memo, in the form that the guides to mid-career
  interviews give for the question. They ask for the parts that are the user's own and write the answer
  as a script in spoken Japanese, and a script checks its figures, its names and its wording. They record
  the time the user measured when reading a script aloud and the points the user confirmed. The user
  says whether 転職理由, 志望理由 and 将来ビジョン connect. A script prints the final checklist of one
  posting. For one posting
  the preparation fits the episodes to the criteria, writes notes of about 90 seconds, links the questions that the
  company's interviews ask to the criteria and runs a mock interview without any rating. The
  interview preparation is the layer above these four: it shows what is prepared and sends the
  request to the next part. The
  user's current salary is never requested, and ranking stays with the user. Use when the user works on a job change in Japan. Requests cover finding
  and checking postings and scout mails and researching companies. They also cover comparing
  offers, fitting application text to a posting, preparing interview episodes, writing spoken
  answers to interview questions and practising the interview. trigger
  words: 転職,
  転職支援, 転職活動, 何から始めればいい, 求人を探して, 求人検索, もっと良い条件, リモートの求人,
  この求人を調べて, 求人票を読んで, この会社を調べて, 企業研究, 会社の評判, 口コミ, 配属先の仕事の実態,
  面接で確かめる点, スカウトメール, 残業と年収の実態, 有価証券報告書, 2 社で迷っている, 内定をどちらにする,
  比較したい, 何を重視するか, 価値観, 条件の重み, 応募書類, 自己PR, 職務要約, 職務経歴書, 履歴書,
  求人に合わせて書き換えて, エピソード, STAR, 経験の棚卸し, やったことの洗い出し, エピソードの整理, エピソードの候補,
  成功体験, 失敗談, 面接で話すエピソード, 深掘り, エピソードの深掘り, 深掘りの続き, 面接で聞かれる質問, 面接の質問, 模擬面接, 面接練習,
  面接準備, 面接対策, 定番の質問, よく聞かれる質問, テンプレ質問, 基本的な質問, 台本, 台本にして, セリフ, 話し言葉, 口語, 自己紹介, 転職理由, 退職理由,
  志望動機, 長所, 短所, 強み, 弱み, キャリアプラン, 将来ビジョン, 希望年収, 逆質問, 企業への質問, 回答を作りたい, メモから回答,
  音読, 声に出して読んだ, 一貫性, ストーリーの一貫性, 最終チェック, チェックリスト, 準備の抜け.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, AskUserQuestion, Agent, ToolSearch, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__get_page_text, mcp__claude-in-chrome__read_page, mcp__claude-in-chrome__find, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__form_input, mcp__claude-in-chrome__tabs_close_mcp
---

# job-change-support

Settles the configuration and resolves company slugs. Runs one of ten procedures:

- the job search
- the posting check
- the company research
- the decision
- the application documents
- the interview preparation, the layer above four procedures:
  - the episode organisation
  - the episode deep dive
  - the answer scripts
  - the preparation for one posting

Each procedure is a file under `references/` and uses only this skill's own files.

## Principles

1. **The first reply carries a deliverable.** No registration comes before the first search result or the first posting check. The only thing the skill settles first is where the data lives.
2. **The user decides.** The skills list options, state the facts with their sources and ask about trade-offs. Ranking and choosing stay with the user (the decision procedure).
3. **Every fact carries a source URL and a grade.** The grade is A (official), B (reliable secondary), C (review sites), D (hearsay); the canonical definition is `references/evidence-grading.md`. The posting check uses grade A sources only. The company research uses A to D, and a sentence resting on C or D names its source, its response count and its bias.
4. **Personal information never leaves the main session.** Every agent of the plugin has web tools, and the permission table of `references/pii-boundary.md` lists them. An agent receives the anonymised condition sheet, or the company name, the posting text and the files under `companies/`. It never receives a path or a value under `career-private/`. The canonical definition is `references/pii-boundary.md`.
5. **The user's data is JSON with one field catalog.** Four files share the field ids, value shape and enumerations of `references/field-catalog.md`: `wishes.json`, `posting-check.json`, `matches/{posting id}.json` and the decision records. `scripts/export_flat.py` writes them to one CSV.
6. **The skill never requests the current salary.** It stays out of every file the procedures build. The one exception is the career map. In that file, every quotation from the user's documents is word for word. The user's own application text is stored as given. The same holds for the answers of the episode interviews and the memos of the answer scripts. The 履歴書 and the 職務経歴書 that the user hands over are stored as given as well. So is the memo about their work. These texts may state it.
7. **One question per AskUserQuestion call.** Every question to the user goes out alone. The check in `references/question-protocol.md` comes first. It covers known answers, state, earlier answers and options. Figures and sentences to correct are asked in a plain message. Both episode interviews and the answer scripts put their questions in plain messages. One message holds three questions at most. The user can ask for one question per message at any time. The skill also sets the order of the candidates and what follows one record. It says each choice in one line and changes it when the user says so (`references/episode-interview-rules.md`).
8. **A reply of the interview preparation is short.** The principle covers the episode organisation and the episode deep dive. It also covers the answer scripts and the preparation for one posting. Together they are the interview preparation procedures. A reply holds the conclusion in at most 3 lines and one file path. It also holds either one block of at most 3 questions or one request. Tables, lists and validation results go into the files and are shown when the user asks for them. A display that the user checks is outside the limit:
   - the list of the career rows
   - the lines of the documents and the memo shown for the inventory
   - the record shown before the request for corrections, and at the start of a deep dive
   - the fields that a deep dive added
   - the lines of a 台本
9. **An episode is named by its content.** A reply or a question refers to each episode by its content in a few words. The same holds for each candidate and each row of the career map. An example is 「障害対応の自動化の件」. The id can stand in brackets after it. The user may type an id.

## Out of scope

- Applying, registering with an agency, replying to a scout. The skills prepare material; the user sends.
- Negotiating salary on the user's behalf.
- Legal and visa advice. Point the user to a lawyer, 行政書士 or 社会保険労務士.
- Benefit and training procedures. Point the user to the MHLW page https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/koyou/kyushokusha_shien/index.html and to Hello Work.
- New-graduate hiring. The skills assume mid-career hiring.
- A written 志望動機, the 職務経歴 section and other application text the document procedure leaves untouched. The answer scripts write the spoken answer to the question on the 志望動機, from the user's memo. Preparation for written exams and aptitude tests is out as well.
- Answers generated during an interview. The scripts and the notes are prepared before it, and the user speaks.

## Path resolution

Only the configuration file decides where the user's data lives. Wherever a skill writes `{DATA_ROOT}`, read it as the `data_root` that this command returns:

```bash
python {SKILL_DIR}/scripts/jc_config.py --show
```

| Exit code | State | Action |
|---|---|---|
| 0 | Configured | Carry `data_root` forward as `{DATA_ROOT}`; `paths` gives every directory and file |
| 1 | Invalid configuration | Show the `errors` and stop until the file is fixed |
| 2 | Not configured | Build the configuration (next section) |

`{SKILL_DIR}` is this skill's absolute path. The configuration file is specified in `docs/configuration.md`.

`python` in every command of this skill stands for the `python` value that `--show` returns. On a machine without a `python` command, run this first command with `python3`.

## Configuration gate

Before any procedure, run `jc_config.py --show`. On exit code 2, ask one AskUserQuestion: where the data should live. Say in the question that the location will hold the user's conditions, the postings they consider and their decisions, and that a folder outside any sync or sharing scope is safer. Offer `~/job-change-data`, `~/Documents/job-change-data` and `./job-change-data`, with any absolute path as the other option. Then:

```bash
python {SKILL_DIR}/scripts/jc_config.py --init --data-root <absolute path>
```

Tell the user the path of the configuration file that was created, and continue.

## Data layout

| Path | Contents | Written by |
|---|---|---|
| `career-private/wishes.json` | The condition sheet: conditions with `must`/`want`, their history, the decisions that used them. Specification `references/wishes-format.md` | job search, decision |
| `career-private/company_index.json` | Company name to slug mapping. Specification `references/company-index-format.md` | main session, posting check |
| `career-private/matches/{posting id}.json` | The match of one posting against the conditions, and its unknown fields. Specification `references/matches-format.md` | posting check (main session) |
| `career-private/decisions/{decision id}.json` | One comparison and its outcome. Specification `references/decision-format.md` | decision |
| `career-private/documents/{posting id}/` | The original text, the memo and the rewritten text of each application document section. Layout in `references/procedure-documents.md` | application documents (main session) |
| `career-private/career/sources/resume.md` | The text of the user's 履歴書, unchanged | episode organisation (main session) |
| `career-private/career/sources/cv.md` | The text of the user's 職務経歴書, unchanged | episode organisation (main session) |
| `career-private/career/sources/chronology.md` | The user's chronology in bullet points, and each addition or correction to the career map, as the user wrote it | episode organisation (main session) |
| `career-private/career/sources/memo.md` | The user's standing memo about their work, unchanged. A memo handed over later is appended to it | episode organisation (main session) |
| `career-private/career/sources/{name}.{YYYYMMDD}.md` | An earlier version of a document, kept so that quotations confirmed from it still resolve | episode organisation (main session) |
| `career-private/career/map.json` | The career map with one entry per job or project that the documents name, each string a quotation of a source. The lines about the employer and the summary sentences are kept apart from the entries. Specification `references/career-map-format.md` | episode organisation (main session) |
| `career-private/episodes/candidates.md` | The inventory of the user's work. It holds one row for each piece of work the user did in a job. The rows come from the documents and the memo as well as from the user. Each row is a candidate for an episode | episode organisation, episode deep dive (main session) |
| `career-private/episodes/{episode id}.answers.md` | The user's answers of the two episode interviews for one episode, unchanged | episode organisation, episode deep dive (main session) |
| `career-private/episodes/{episode id}.json` | The STAR record of one episode. The organisation writes its frame, and each round of the deep dive adds to it. Specification `references/episode-format.md` | episode organisation, episode deep dive (main session) |
| `career-private/talks/{posting id}/` | The criteria of one posting with the episode chosen for each (`index.md`), one notes file per criterion, the question table (`questions.md`) and the mock interviews (`mock/`). Layout in `references/procedure-episodes.md` | preparation for one posting (main session) |
| `career-private/interview/common/{question id}.memo.md`, `.json`, `.md` | The answer to one interview question for any employer: the user's memo unchanged, the answer record that sorts its points into the elements of the answer template, and the script in spoken Japanese. Specification `references/interview-script-format.md` | answer scripts (main session) |
| `career-private/interview/{posting id}/{question id}.memo.md`, `.json`, `.md` | The same three files for an answer written for one posting | answer scripts (main session) |
| `career-private/interview/common/story.json`, `career-private/interview/{posting id}/story.json` | The story file of one scope. It records which answers tell the story of the job change and whether the user finds that each leads to the next. Specification `references/interview-script-format.md` | answer scripts (main session) |
| `companies/{company slug}/postings/{posting id}/posting-check.json` | One posting and the company's official figures. Specification `references/posting-check-format.md` | posting researcher, main session |
| `companies/{company slug}/research/{YYYYMMDD}/` | The files of one company research run, from `brief.md` to `report.ja.md` and `sources.md`. Layout in `references/procedure-company-research.md` | research lead, company collectors |
| `job-search/{search id}/job_search_results.json` | One search run. Specification `references/job-search-format.md` | job searcher, main session |
| `export/flat.csv` | Every value of the four JSON types as one row per candidate and field. `scripts/export_flat.py` | main session on request |

Everything under `career-private/` is personal information. `companies/` and `job-search/` hold no personal information; the agents with web tools read and write only there. A `companies/{company slug}/documents/` folder left by version 1.x holds application documents with career facts, and no procedure or agent of this version opens it. Older files from version 1.x (`profile.json`, `axis.json`, `profile_interview_notes.md`, files directly under `documents/`) are left where they are and are neither read nor deleted by this version.

## Company slug resolution

A company slug is an optional prefix (one uppercase letter plus `_`) and a body. The body holds alphanumerics, hyphens or Japanese characters. An example is `S_サンプル商事`. `company_index.json` maps every name and alias to one slug. Before any per-company work:

```bash
python {SKILL_DIR}/scripts/validate_company_index.py {DATA_ROOT}/career-private/company_index.json
```

On FAIL, repair the list with the user following "Repairing a broken list" in `references/company-index-format.md`. When the list does not exist, create `{"schema_version": 1, "companies": {}}`. Resolve the name in the request against `name` and `aliases`; when there is no match, derive a slug once, register it, and create `companies/{slug}/`. Pass an agent with web tools only the slug, never the list.

## Procedures

| Request | Procedure | Examples |
|---|---|---|
| Find postings | `references/procedure-job-search.md` | 「求人を探したい」「リモート中心で年収 600 万円以上の求人」「もっと良い条件を探したい」 |
| Check one posting or company | `references/procedure-posting-check.md` | 「この求人を調べて」「この URL の求人を読んで」「スカウトメールが来た」「この会社の残業と年収の実態は」 |
| Research one company in depth | `references/procedure-company-research.md` | 「{会社名}」「{会社名}を調べて」「企業研究をして」「この会社を詳しく調べて」「口コミや報道も含めて」「配属先の仕事の実態を知りたい」「面接で何を確かめるべきか」 |
| Compare and decide | `references/procedure-decision.md` | 「2 社で迷っている」「内定をどちらにするか」「何を重視するか整理したい」「価値観を記録したい」 |
| Rewrite application text for a posting | `references/procedure-documents.md` | 「この求人に合わせて自己PRを書き換えて」「職務要約を応募先に合わせて直して」「履歴書の自己PRをこの会社向けにして」 |
| Prepare for interviews as a whole: show what is prepared and choose the next part | `references/procedure-interview-prep.md` | 「面接準備をしたい」「面接対策を始めたい」「面接まであと 1 週間ある」 |
| Organise work episodes: read the 履歴書 and the 職務経歴書, take stock of what the user did in each job and record one piece of work in STAR order | `references/procedure-episode-organize.md` | 「エピソードを整理したい」「経験の棚卸しをしたい」「この案件でやったことを洗い出したい」「成功体験を STAR で整理して」「職務経歴書からエピソードを作りたい」「エピソードの候補を追加したい」 |
| Deepen a stored episode with the follow-up questions of an interviewer | `references/procedure-episode-deep-dive.md` | 「エピソードを深掘りしたい」「障害対応の自動化の件を深掘りして」「e003 を深掘りして」「深掘りの続きをしたい」「面接で突っ込まれる点を準備したい」 |
| Write the answer to a standard interview question as a spoken script. The draft comes from the user's documents, records and memo. The procedure also records a reading aloud, checks that three answers connect and prints the final checklist | `references/procedure-interview-scripts.md` | 「自己紹介を台本にして」「転職理由の答えを作りたい」「このメモを面接で話せる形にして」「定番の質問を準備したい」「テンプレ的な質問の対策をして」「面接の基本的な質問に答えられるようにしたい」「{会社名}の志望動機を話せるようにしたい」「逆質問を準備したい」「自己紹介を読んだ。58 秒」「転職理由と志望動機がつながるか確かめたい」「{会社名}の面接の最終チェックをしたい」 |
| Prepare the interviews of one posting. The procedure fits the episodes to the posting. It also lists the questions of the interviews and runs a mock interview | `references/procedure-episodes.md` | 「{会社名}の面接に向けてエピソードを合わせて」「{会社名}の面接で聞かれる質問を調べて」「{会社名}の模擬面接をして」 |

A request about a company with a posting at hand goes to the posting check first. The company research then adds secondary sources and a verified report on top of it. A company name with no posting goes to the company research. It starts without a question and hands the run to the research lead. A request to rewrite application text goes to the application document procedure. It runs the posting check first when the posting has none. A request to organise episodes or to review past work goes to the episode organisation. A request to put an experience in STAR order goes there too. So does a request that hands over a 履歴書 or a 職務経歴書 for episodes. A request that hands over a memo about the work the user did goes there as well. In these hand-over cases the organisation builds the career map first. A request to deepen an episode goes to the episode deep dive. The deep dive runs the organisation first when no record is stored. A request about episodes that gives a posting or a company goes to Parts 2 and 3 of the preparation for one posting. Part 4 takes a request for the questions of a company's interviews. A request for a mock interview goes to Part 5. A request that states an interview question goes to the answer scripts. So does one that hands over a memo of what the user wants to say in an interview. A request with a posting or a company in it gets a script written for that posting. A report of a reading aloud goes to the section Reading aloud of the answer scripts. The section The story of three answers takes a request to see whether 転職理由 and 志望理由 and 将来ビジョン connect. A request for a last check before an interview goes to its section The final checklist. A request for interview preparation may give none of these parts. It goes to the interview preparation. That procedure shows the state, and the user is asked where to start. When the request fits none of these, give the recommended order in one line. Search first, then check the postings the user wants to consider. Research the companies that remain and compare them. For each posting the user applies to, rewrite the application text and prepare the episode notes. The episode organisation and the deep dive can run at any point even before a posting exists. So can the answer scripts for the questions every interview asks. Read the procedure file and follow it with `{DATA_ROOT}` resolved. Start the reply with the conclusion itself, and include only sections that have content.

## Harness without sub-agents

On a harness that cannot launch sub-agents (Codex), the procedure reads the role prompt under `references/roles/` and performs the role itself. The procedure is `references/role-execution.md`.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--show`, `--init --data-root <path>`, `--path <key>`. Exit 0 configured, 1 invalid, 2 unconfigured |
| `scripts/validate_company_index.py` | Validates `company_index.json`. Exit 0 PASS, 1 FAIL |
| `scripts/validate_wishes.py` | Validates `wishes.json`. Exit 0 PASS, 1 FAIL |
| `scripts/field_catalog.py` | Loads `references/field-catalog.md`; imported by every validator |
| `scripts/export_flat.py` | `--data-root {DATA_ROOT} [--out <csv>]`. Writes the four JSON types as one CSV |
| `scripts/merge_search_results.py` | Job search. `{dir} [--json]` merges the partial files; `{dir} --cleanup` deletes them. Exit 0 success, 1 failure |
| `scripts/validate_job_search_results.py` | Job search. Exit 0 PASS, 1 FAIL |
| `scripts/validate_posting_check.py` | Posting check. Exit 0 PASS, 1 FAIL |
| `scripts/validate_matches.py` | Posting check. Exit 0 PASS, 1 FAIL |
| `scripts/validate_decision.py` | Decision. `--fill` computes the derived values. Exit 0 PASS, 1 FAIL |
| `scripts/validate_document.py` | Application documents. `{rewritten} --original {original} [--memo {memo}] [--target {file} ...]` reports the figures and names the user's text lacks. Exit 0 PASS, 1 FAIL |
| `scripts/validate_episode.py` | Episodes. `{record} --answers {answers} [--notes {notes} [--target {file} ...]] [--source {file} ...]` reports each figure and name that the user's answers lack. Exit 0 PASS, 1 FAIL |
| `scripts/check_mock.py` | Episodes, mock interview. `{mock} --answers {answers} [--answers ...] [--target {file} ...]` lists each figure and name in the mock answers of the user that every answers file and every target file lacks. Exit 0 none, 1 listed, 2 unreadable |
| `scripts/docx_text.py` | Episode organisation. `{file.docx} --out {text file}` writes the text of a Word file, one line per paragraph or table row. Exit 0 success, 1 for a file that is no Word document |
| `scripts/validate_career_map.py` | Episode organisation. `{map.json} --source {file} [--source {file} ...] [--json]` checks that every quote of the career map occurs in its source, lists what the map leaves out and reports a line of the company outline that sits in a job. Exit 0 PASS, 1 FAIL |
| `scripts/episode_status.py` | Episodes. `{episodes directory} [--map {map.json}] [--json]` lists the stage of every episode and the rounds of the deep dive left. It lists the candidates without a record and the records that sum up a whole job. It also lists the count for each theme and the jobs whose inventory does not hold any line of the user. The list by map row prints the headline of each record beside its id. Exit 0 listed, 2 unreadable |
| `scripts/interview_catalog.py` | Loads the five tables of `references/interview-question-templates.md` and the wording table of `references/spoken-style.md`; imported by the two scripts below |
| `scripts/validate_script.py` | Answer scripts. `{record} --memo {memo} [--memo {file} ...] [--script {script} [--target {file} ...]]` reports each figure and name that the user's memo lacks, and each line of the script that is not spoken wording. Exit 0 PASS, 1 FAIL |
| `scripts/interview_status.py` | Interview preparation. `{interview directory} [--json]` lists the files and the reading aloud of every answer and the core questions without a script. `--checklist {scope} [--talks {talks directory}]` prints the final checklist of one scope. Exit 0 listed, 2 unreadable |
| `scripts/validate_story.py` | Answer scripts. `{story.json}` checks the story file of one scope and the answer records it refers to. Exit 0 PASS, 1 FAIL |
| `scripts/research_team/*.py` | Company research. `verify_claims.py`, and copies of research-team's `triage_sources.py`, `fetch_page.py`, `check.py` and `report_check.py` (`NOTICE-research-team.md` beside them). The usage table is in `references/procedure-company-research.md` |

Fictitious examples are under `assets/`. The unit tests live in the development checkout and are left out of an installed plugin: `cd {SKILL_DIR} && python -m unittest discover -s scripts/tests`.

## References

| File | Holds |
|---|---|
| `references/field-catalog.md` | Field ids, value shape, common rules, enumerations and their Japanese labels |
| `references/wishes-format.md` | `wishes.json` |
| `references/company-index-format.md` | `company_index.json` and the slug form |
| `references/pii-boundary.md` | The personal-information boundary and each agent's permission |
| `references/evidence-grading.md` | Grades A to D and how to word a claim on each |
| `references/role-execution.md` | Running a role without sub-agents |
| `references/question-protocol.md` | One question per AskUserQuestion call, the tool's constraints, the check before asking, contradictory answers |
| `references/career-map-format.md` | The career map `career/map.json` and the checks of `validate_career_map.py` |
| `references/episode-format.md` | The episode record, the answers file, the candidates file, the notes file, the question table, the mock interview file and the checks of `validate_episode.py`, `episode_status.py` and `check_mock.py` |
| `references/episode-interview-rules.md` | The rules the two episode interviews share: the size of one sitting, the answers 覚えていない, あとで and 中断, the unit of the questions and the probes |
| `references/interview-questions.md` | The questions that mid-career interviews in Japan ask, with their intents and stages, and the questions left out of the practice |
| `references/interview-question-templates.md` | The catalog of standard interview questions with their wordings and intents, and the answer template of each with its elements and length. Also the checks on a memo, the self-checks after a reading aloud and the items of the final checklist |
| `references/spoken-style.md` | The rules of spoken Japanese for an interview answer, the way from a memo to spoken lines, and the wording table that `validate_script.py` reads |
| `references/interview-script-format.md` | The memo, the answer record and the script of one answer, and the story file of one scope. Also the checks of `validate_script.py`, `validate_story.py` and `interview_status.py` |
| `references/procedure-job-search.md`, `references/procedure-posting-check.md`, `references/procedure-company-research.md`, `references/procedure-decision.md`, `references/procedure-documents.md`, `references/procedure-interview-prep.md`, `references/procedure-episode-organize.md`, `references/procedure-episode-deep-dive.md`, `references/procedure-interview-scripts.md`, `references/procedure-episodes.md` | The procedure files. Each lists the references it reads |
