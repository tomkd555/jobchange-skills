# Episode procedure

Draws out episodes from the user's work in an interview and stores each one in STAR order. For one posting it then lists the employer's criteria and lets the user choose an episode for each. It writes notes to speak from for each choice. The parts of STAR keep the user's definitions:

```text
SITUATION（状況）：自身が置かれた状況や仕事内容を説明する。
TASK（タスク）：自身が達成しなければならなかった目標を説明する。
ACTION（アクション）：自身がどのような行動をとったのかを説明する。
RESULT（結果）：自身の行動の結果を説明する。
```

The procedure runs in the main session only, with no agent. No web tool therefore receives what the user says about their career. A script compares every figure and name of the record and of the notes with the user's answers.

| Part | Input | Output |
|---|---|---|
| 1 Episode interview | The user's answers | `episodes/{episode id}.answers.md`, `episodes/{episode id}.json` |
| 2 Criteria of one posting | `posting-check.json`, the newest research report, criteria the request states | The criteria table of the reply and of `talks/{posting id}/index.md` |
| 3 Notes for one posting | One stored episode and one criterion it answers | `talks/{posting id}/{NN}-{episode id}.md` |

Part 1 runs alone when the request comes without a posting, and the stored episodes then serve any employer. Parts 2 and 3 run when the request gives a posting or a company. They send each criterion that has no stored episode back to Part 1.

## Principles

1. **The user's answers are the only source of an episode's facts.** The record and the notes take each period, figure, role, name and result from the answers file. A question states only the figures and names that the user has already said. Every fact in the answers file therefore comes from the user's own memory.
2. **One full record, and the emphasis chosen per employer.** The answers file is the log of facts. The record is its index in STAR order, complete and in the order of events. The emphasis for one employer is chosen in Part 3, for one criterion at a time. The Hello Work pamphlet says the content to stress differs by the company applied to [hellowork]. Preparation helps through knowing the criteria the employer assesses [atic-2009, atic-2014].
3. **Parts 2 and 3 read stored files alone.** Their inputs are the answers files, the records, the posting check and the report. The conversation of Part 1 is left out. They therefore give the same result in a new session.
4. **A script checks the result.** `scripts/validate_episode.py` reports every figure and name that the answers lack. The check of a record and of a notes file is this script alone.
5. **The notes are lines to speak from, prepared before the interview.** Amazon advises against memorizing STAR answers [amazon-3tips]. Employers treat generated answers during an interview as grounds for disqualification [itpro]. The procedure prepares material, and the user speaks.
6. **The user chooses the episode for each criterion.** The procedure quotes the sentences that show a criterion and proposes an order. Ratings of an episode and predicted interview questions stay out of the reply.
7. **The answers are stored as the user gave them.** An employer name or a salary is never asked for. The user's own answers may state either, and the files under `episodes/` and `talks/` keep them unchanged. These files stay in the main session.

Out of scope: predicted interview questions, mock interviews and exam preparation.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/episodes/{episode id}.answers.md` | The user's answers of one episode interview, unchanged, one answer per paragraph, in the order given. The question text is left out | main session |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode. Specification `references/episode-format.md` | main session |
| `career-private/talks/{posting id}/index.md` | The criteria of one posting with their sources, and the episode chosen for each | main session |
| `career-private/talks/{posting id}/{NN}-{episode id}.md` | The notes of one episode for one criterion of that posting | main session |
| `companies/{slug}/postings/{posting id}/posting-check.json` | The posting's terms and requirements. `references/posting-check-format.md` | read here; written by the posting check |
| `companies/{slug}/research/{YYYYMMDD}/report.md`, `report.ja.md` | The company research report and its Japanese translation | read here when a run exists; written by the company research |

`{episode id}` is `e` plus three digits, the next free number in `episodes/`. `{NN}` is the two-digit row number of the criterion in `index.md`. One episode can answer several criteria, each from its own angle [amazon-8]. Each criterion therefore has its own notes file.

In the commands below, `{EP}` = `{DATA_ROOT}/career-private/episodes` and `{TALK}` = `{DATA_ROOT}/career-private/talks/{posting id}`. `{POSTING}` = `{DATA_ROOT}/companies/{slug}/postings/{posting id}`, and `{RUN}` = the newest research run of the company.

## Part 1 Episode interview

The questions of the episode interview are plain messages. AskUserQuestion carries the three choices: the theme, the unit of the questions and whether to record another episode. Each answer is appended to `{episode id}.answers.md` when it arrives, as the user wrote it.

Before Step 1, look in `{EP}` for an answers file that has no record beside it. When one exists, continue that episode. Ask Step 1 again and read the answers. The interview goes on at the first field they leave open. A paragraph that fits several fields, such as a 覚えていない after a block, leaves all of them open. Those fields are asked again.

### Single form and block form

The person interviewed chooses the unit of the questions in Step 1b.

- **Single form.** Each message holds one question, as `references/question-protocol.md` prescribes for an answer in free text. Steps 5 to 9 walk the table below one row at a time.
- **Block form.** Steps 5 to 9 go out as four messages. Each message gives its block name and lists the single questions of the block as numbered lines.

Steps 2 to 4 and Step 10 are the same in both forms.

| Block | Field | Single question |
|---|---|---|
| 状況と役割 | `period`, `situation` | その出来事の時期と、チームの体制を教えてください。 |
| 状況と役割 | `role` | その中で、ご自身の担当と責任の範囲は何でしたか。 |
| 目標と制約 | `task` | そのとき達成すべき目標は何でしたか。 |
| 目標と制約 | `success_measure` | 目標の達成は、何で判定することになっていましたか。 |
| 目標と制約 | `constraints` | その仕事を難しくしていた制約や障害は何でしたか。 |
| 行動と理由 | `actions[].did` | {場面} では、ご自身は何をして、何を言い、何を考えましたか。 |
| 行動と理由 | `actions[].reason` | その方法を選んだ理由は何でしたか。 |
| 結果と学び | `result` | その行動の結果、何が変わりましたか。数値で表せるものは数値で教えてください。 |
| 結果と学び | `lesson` | この出来事から学んだことと、もう一度行うなら変える点を教えてください。 |

A block message takes this form:

```text
目標と制約について伺います。
1. そのとき達成すべき目標は何でしたか。
2. 目標の達成は、何で判定することになっていましたか。
3. その仕事を難しくしていた制約や障害は何でしたか。
```

The message of 行動と理由 asks for every scene of Step 4 at once: its first line is 「行動と理由について伺います。先ほど挙げた場面ごとに答えてください。」, and `{場面}` in its first question reads それぞれの場面.

After a block's answer, fill the fields of that block before the next block goes out:

1. Map the answer to the fields of the block by the table. A field is open when the answer lacks a sentence for it.
2. Ask the single question of each open field, one message each, in the order of the table. Each field is asked once.
3. An answer of 覚えていない sets the field to `null` and adds it to `not_recalled`. A second answer that still lacks content for the field does the same.
4. In 行動と理由, every scene of Step 4 needs one `did`. A scene without one gets the `did` question with that scene as `{場面}`. Every `did` without a `reason` gets the reason question once. A `reason` still open after it stays `null`.

The single form ends each row the same way. Both forms therefore end with every nullable field either filled or listed in `not_recalled`. A question whose answer the earlier answers already hold is skipped.

### Steps

| Step | What the main session does | Fixed wording |
|---|---|---|
| 1 Theme | Without a posting: one AskUserQuestion, with the themes that have no stored episode first. A theme the user writes through Other is recorded as `other`. Its wording goes into the answers file as the first answer. With a criterion from Part 2: the theme is `requirement`, and this question is skipped | 成功した仕事／失敗から学んだ仕事／最も難しかった仕事 |
| 1b Unit | One AskUserQuestion at the first episode of a session. Later episodes keep the answer | 1 問ずつ答える／4 つのまとまりで答える |
| 2 Briefing | One message before the lead question | 1 つの出来事について順に伺います。ご自身がしたことは「私は」で話してください。覚えていない点は「覚えていない」と答えてください。 |
| 3 Lead question | Asks for the top case of the theme, one event, with time to recall and concrete cues | The table of lead questions below |
| 4 First account | Headline and scenes, received with no question in between | その出来事に見出しを 1 行で付けてください。続けて、主な場面を 3〜5 個、起きた順に挙げてください。 |
| 5 Context | Period and team, then the user's own role | The rows of 状況と役割 |
| 6 Task | Goal, success measure, constraints | The rows of 目標と制約 |
| 7 Actions | Each scene in order: the action with its words and thoughts, then the reason for the choice | The rows of 行動と理由 |
| 8 Result | The change and its figures | The row of `result` |
| 9 Lesson | What the user learned and what the user changes next time | The row of `lesson` |
| 10 Confidential items | Names, amounts and unreleased matters, with the wording to use in their place | ここまでの話に、社外で話せない社名、金額、未公表の内容はありますか。ある場合は、その言葉と、代わりに使う言い方を教えてください。 |
| 11 Record | Writes the record and runs the validator. Shows the record and requests corrections | 違うところだけ教えてください。 |
| 12 Next | One AskUserQuestion: another theme or the end | 別のエピソードを記録する／終了する |

Lead questions of Step 3. Each one ends with the same second sentence: 案件、相手、時期を手がかりに、時間をかけて思い出してください。

| Theme | First sentence |
|---|---|
| `success` | これまでの仕事で、最も成果が大きかった出来事を 1 つ挙げてください。 |
| `failure` | これまでの仕事で、失敗から最も多くを学んだ出来事を 1 つ挙げてください。 |
| `hardest` | これまでの仕事で、最も難しかった出来事を 1 つ挙げてください。 |
| `requirement` | 応募先の評価基準「{criterion}」に最も近い仕事のうち、成果が最も大きかった出来事を 1 つ挙げてください。 |
| `other` | {the user's theme} の仕事のうち、成果が最も大きかった出来事を 1 つ挙げてください。 |

The sources behind the steps:

- The themes are the 成功談 and the 失敗談 that mid-career interviews in Japan ask for [mynavi]. The hardest work is the third theme because published rating scales rate the difficulty an action met [opm, tldv].
- The briefing gives 「私は」 as the form to speak in and allows 覚えていない. The interview script of the Behavioral Event Interview gives the same instruction to the person interviewed [bei]. An instruction to report without guessing is a component of the cognitive interview [ci-meta].
- The lead question requests the top case, one event, with cues and time. Priming for the best case raised the consistency of answers to behaviour questions [bdi-priming]. Recruiters ask for one specific example [amazon-tips, ku], and concrete cues help the recall of one event [memory].
- The first account comes whole. The Behavioral Event Interview opens with a headline and the main scenes [bei]. The cognitive interview takes a free account before its questions [ci-review, ci-meta].
- Steps 5 to 9 follow the fields that the published guides give:
  - the context and the user's own part [ci-meta, opm, amazon-guide]
  - how success was judged [amazon-3tips]
  - the action in the first person with its reason [bei, opm, kaonavi]
  - the result with figures [amazon-tips, opm, tldv]
  - the lesson [amazon-guide, opm]
- Steps 7 and 8 take the most questions. Candidates' own stories run thin on action and result [storytelling].
- Step 10 exists because recruiters warn against disclosing confidential matters of an employer [amazon-mistakes, crex].
- Step 12 offers another theme because a candidate brings several episodes to one interview [kaonavi, amazon-lp].

### Rules of the episode interview

- A read-back repeats the user's words.
- The probes in the table answer three faults. Each probe is used once per answer. They apply to block answers as they do to single answers.

  | Fault in the answer | Probe |
  |---|---|
  | The subject is 「私たち」 | 「私たち」のうち、ご自身がした部分はどれですか。 |
  | A general statement, or a hypothetical | そのとき実際にしたことを、1 つの場面で教えてください。 |

  The Behavioral Event Interview script holds both probes [bei]. The critical incident technique requests what happened in one incident [ecit].
- A field answered with 覚えていない gets `null` and an entry in `not_recalled`. The episode interview then moves on. Pressing for an answer invites a guess [ci-meta]. In a field experiment of structured interviews, follow-up probes went with more faking [faking].
- The episode interview never requests the current employer's name or the current salary.

### Step 11 Record

1. Write `{EP}/{episode id}.json` with the Write tool, by `references/episode-format.md`. Each string takes its figures, Latin and katakana words and names from the answers file in the user's form.
2. Validate:

   ```bash
   python {SKILL_DIR}/scripts/validate_episode.py {EP}/{episode id}.json --answers {EP}/{episode id}.answers.md
   ```

   | Result | Action |
   |---|---|
   | ERROR on a field rule | Correct the record and run the script again |
   | ERROR on an item absent from the answers | Rewrite the string in the user's form and run the script again. When the record needs an item the answers lack, ask the user for it in a plain message. The formal name behind an abbreviation is an example. Append the answer to the answers file and run the script again |
   | WARN on a `null` field | Ask the single question of that field, then write the answer or the `not_recalled` entry |
   | PASS | Go on |

3. Show the record under the four STAR labels and 学び, and ask 「違うところだけ教えてください。」. A correction is appended to the answers file before the record changes. Then the script runs again. The script compares the record with the whole answers file. A value the user has corrected therefore still passes it. After a correction, show the changed fields again in the corrected wording. The user's reply confirms them.
4. The reply that closes Part 1 gives:
   - the record
   - the `not_recalled` fields
   - the result line of the script
   - the two file paths

   It says that the notes for one posting can start in a new session. It gives a request such as 「{会社名} の面接に向けてエピソードを合わせて」 as an example.

## Part 2 Criteria of one posting

1. Identify the posting and its `posting-check.json` as item 1 of Step 1 and items 1 and 2 of Step 2 of `references/procedure-documents.md` do. A posting without a posting check gets one first (`references/procedure-posting-check.md`).
2. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `report.md`. Read `report.ja.md` for the Japanese wording when the run holds it. A company without a research run continues on the posting check and the request alone. The reply says that a company research adds the criteria the company states.
3. List the criteria with their source and their quoted wording:
   - `requirements_must` and `requirements_want` of the posting check (求人の必須要件, 求人の歓迎要件)
   - the philosophy, the 行動指針 and the 求める人物像 that the section `The company` of the report quotes (企業研究レポート)
   - criteria the request itself states, in the user's words (依頼文)
4. Read every record and answers file under `{EP}` from disk. Answer one question from the record for each criterion and each episode: does a sentence of the record show what the criterion names in the user's own case? Quote the sentence before the answer. The answer is YES only with a quoted sentence that describes the work or the conduct itself.
   - A criterion that names work, a skill or experience is shown by these fields. They are `role`, `task` and the `did` of an action.
   - A criterion that names conduct or a value is shown by these fields. They are the `reason` of an action, `constraints` together with the action taken under them, and `lesson`. The published scales rate the self-direction of an action and the difficulty it met [kaonavi, opm, tldv].
   - A criterion with no YES gets 0 件.
5. Order the episodes of each criterion by the number of quoted sentences. On a tie the newer `recorded_at` comes first. Show the table with the first episode proposed for each criterion and its quoted sentences. Ask in a plain message for the rows to change. The user chooses the episode for each criterion, or none.
6. Run Part 1 for each criterion with 0 件 that the user wants covered. Use the theme `requirement` and that criterion.
7. Write `{TALK}/index.md`:

   ```markdown
   # {company name} {job_title}（{posting id}）

   | No. | 評価基準 | 出典 | エピソード | 根拠の記述 |
   |---|---|---|---|---|
   | 01 | {criterion in the source's wording} | 求人の必須要件 | e001 {headline} | {quoted sentences} |
   | 02 | {criterion} | 企業研究レポート | 0 件 | |
   ```

   A later run for the same posting keeps the row number of each criterion. A new criterion takes the next number.

## Part 3 Notes

Write one file per criterion with a chosen episode. Its path is `{TALK}/{NN}-{episode id}.md`. Write it once with the Write tool, from the record and the answers file of that episode:

```markdown
# {headline}

応募先の評価基準: {criterion in the source's wording}（{求人の必須要件 | 求人の歓迎要件 | 企業研究レポート | 依頼文}）

## SITUATION（状況）
{one line that stands alone}
- {detail line}

## TASK（タスク）
## ACTION（アクション）
## RESULT（結果）
## 学び
```

- Each block opens with one line that can be said alone. The detail lines under it serve follow-up questions [par, amazon-8].
- The opening line of each block is chosen for the criterion of the file. SITUATION opens with the circumstance that the criterion bears on. TASK opens with the goal or the constraint it bears on. ACTION opens with the action quoted for the criterion in Part 2. RESULT opens with what that action produced. The other content of the record follows as detail lines in the record's order.
- The same episode told for another criterion is another file with other opening lines. The record stays as it is.
- The notes write figures and names as the record has them. A `confidential` item is left out, and its `say_instead` wording takes its place where the record has one. The title follows the same rule: it is the headline with each `confidential` item replaced.
- A `null` field leaves its line out, and 学び is left out when `lesson` is `null`.
- When a later run changes the episode of a row, the new file takes the new name. The reply gives the earlier file, which stays in place.

Validate each file:

```bash
python {SKILL_DIR}/scripts/validate_episode.py {EP}/{episode id}.json --answers {EP}/{episode id}.answers.md --notes {TALK}/{NN}-{episode id}.md --target {POSTING}/posting-check.json --target {RUN}/report.md --target {RUN}/report.ja.md
```

Pass each of the two report files that the run holds. Leave both out when the company has no run.

| Result | Action |
|---|---|
| ERROR | Rewrite the line from the record and run the script again |
| WARN on a word from a target | Keep it where the line is about the company. Where the line is about the user's work, rewrite it from the record |
| PASS | Go to the reply |

Reply in Japanese, conclusion first, built from the files of this run:

1. 評価基準とエピソード: the table of `index.md`.
2. メモ: the notes of each criterion.
3. 検証: the result line of `validate_episode.py` for each file. Then each WARN item and the `not_recalled` fields of each episode used.
4. The paths of the files written.

## Validation (validate_episode.py)

```
python validate_episode.py <episode.json> --answers <answers.md> [--notes <notes.md> [--target <file> ...]] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL. The list of ERROR and WARN checks is in `references/episode-format.md`.

The script compares four kinds of items with the answers: figures, Latin words, katakana words and names. These are the career facts, and they stay at ERROR, as in `scripts/validate_document.py`. Kanji and hiragana wording, the order of the sentences and the 文体 are free.

`--target` is optional and repeatable. With no `--target`, the notes are compared with the answers alone. A `--target` path that cannot be read is ERROR, and so is `--target` given without `--notes`.

The fixed `## ` headings of a notes file, in order. The first four are the user's own labels, and 学び is optional.

| Heading |
|---|
| `SITUATION（状況）` |
| `TASK（タスク）` |
| `ACTION（アクション）` |
| `RESULT（結果）` |
| `学び` |

The words of the criterion line belong to the employer. The first line that opens with `応募先の評価基準:` before the first heading is therefore left out of the comparison.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path episodes` and `--path talks` print the two directories |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--notes {notes} [--target {file} ...]] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |

## References

| File | Holds | Read at |
|---|---|---|
| `references/episode-format.md` | The record, the answers file, the notes file and the validator's checks | Parts 1 and 3 |
| `references/posting-check-format.md` | `posting-check.json` and the requirement fields | Part 2 |
| `references/procedure-posting-check.md` | The posting check, run first when the posting has none | Part 2 |
| `references/procedure-company-research.md` | The layout of a research run and its report | Part 2 |
| `references/procedure-documents.md` | How a posting and its posting check are identified | Part 2 |
| `references/pii-boundary.md` | That `episodes/` and `talks/` stay in the main session | Every part |
| `references/question-protocol.md` | One question per AskUserQuestion call, free text in plain messages, and the block form | Part 1 |

## Sources

Read on 2026-12-08. A date is the one the page or the paper states.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| amazon-8 | Amazon Japan (About Amazon) | Amazon採用担当者が語る、入社に至る優れた応募者が押さえている8つのポイント | 2025-06-04 | https://www.aboutamazon.jp/news/working-at-amazon/8-things-amazon-recruiters-say-top-job-candidates-do |
| amazon-guide | Amazon (About Amazon) | Amazon interview process: A step-by-step guide | 2025-04-08 | https://www.aboutamazon.com/news/workplace/amazon-interview-guide |
| amazon-lp | Amazon (About Amazon) | How to use Amazon's Leadership Principles in your interview | 2025-05-14 | https://www.aboutamazon.com/news/workplace/amazon-leadership-principles-interview |
| amazon-tips | Amazon (About Amazon) | 11 Amazon interview tips from recruiters and hiring managers | 2024-02-06 | https://www.aboutamazon.com/news/workplace/recruiters-offer-their-best-tips-for-interviewing-at-amazon |
| amazon-3tips | Amazon (About Amazon) | An Amazon recruiting manager offers his 3 best tips for a successful job interview | 2024-01-26 | https://www.aboutamazon.com/news/workplace/amazon-interview-best-tips |
| amazon-mistakes | Amazon (About Amazon) | 6 things you should never do in an Amazon job interview | 2024-10-07 | https://www.aboutamazon.com/news/workplace/amazon-job-interview-mistakes |
| bei | Public Impact / Opportunity Culture | Behavioral Event Interview Script and Notetaker Script | 2026 | https://docs.google.com/document/d/1IU6LooLR_QYt69bEu5RCDI13nvTYlYxwsuVBzCiAbjs/export?format=pdf |
| ku | University of Kansas Human Resources | Behavioral Interview Questions | 2024 | https://humanresources.ku.edu/behavioral-interview-questions |
| ci-review | Psychology, Crime and the Law (Memon and Higham) | A review of the cognitive interview | undated copy | https://web-archive.southampton.ac.uk/cogprints.org/640/1/memon.ci_review.html |
| ci-meta | Psychology, Public Policy, and Law | The Cognitive Interview: A meta-analytic review and study space analysis of the past 25 years | 2010 | https://repository.royalholloway.ac.uk/items/2f9938b0-c01b-7310-9ec8-e0aee92c9d17/9/Memon_Meissner_et_al_2010.pdf |
| ecit | Canadian Journal of Counselling and Psychotherapy | Using the Enhanced Critical Incident Technique in Counselling Psychology Research | 2009 | https://journalhosting.ucalgary.ca/index.php/rcc/article/download/58863/44332 |
| bdi-priming | Personnel Assessment and Decisions | Enhancing Consistency of Maximal Responding in Behavior Description Interviews: An Exploration of Priming and Response Length | 2024 | https://doi.org/10.25035/pad.2024.01.001 |
| memory | Consciousness and Cognition | Direct and generative autobiographical memory retrieval: How different are they? | 2019 | https://pure.au.dk/ws/files/169169234/Direct_and_generative_autobiographical_memory_retrieval_Accepted_manuscript_2019.pdf |
| tldv | tl;dv | tl;dr of Behavioral Interview Questions | undated page | https://tldv.io/blog/behavioral-interview-questions/ |
| kaonavi | カオナビ | コンピテンシー面接とは? 質問例と評価方法、手順、評価シート | undated page | https://www.kaonavi.jp/dictionary/competency_mensetsu/ |
| storytelling | Journal of Business and Psychology | Storytelling in the Selection Interview? How Applicants Respond to Past Behavior Questions | 2014 | https://link.springer.com/article/10.1007/s10869-014-9350-0 |
| atic-2009 | Human Performance | I Know What You Want to Know (short title) | 2009 | https://doi.org/10.1080/08959280903120295 |
| atic-2014 | Human Performance | The Ability to Identify Criteria (short title) | 2014 | https://doi.org/10.1080/08959285.2014.882927 |
| hellowork | Ministry of Health, Labour and Welfare / Hello Work | 職務経歴書の作り方 | 2019-08 | https://www.hellowork.mhlw.go.jp/doc/shokurekisho_pamphlet_202005.pdf |
| par | Indeed | A Definitive Guide to the PAR Method | undated page | https://www.indeed.com/career-advice/interviewing/par-method |
| itpro | ITPro | Amazon bans AI tools during job interviews | 2025 | https://www.itpro.com/business/careers-and-training/amazon-bans-ai-tools-during-job-interviews |
| crex | CREX | 転職活動の守秘義務はどこまで?面接で話していいことの具体例 | undated page | https://crexgroup.com/ja/tenshoku/career-preparation/jjob-change-confidentiality-guide/ |
| faking | Purdue University | Essays on faking in the employment interview | 2005 | https://docs.lib.purdue.edu/dissertations/AAI3210738 |
| mynavi | マイナビエージェント | 中途採用・転職面接の質問と回答例まとめ | 2026-01-08 | https://mynavi-agent.jp/knowhow/career_interview/ |
| opm | U.S. Office of Personnel Management | Structured Interviews: A Practical Guide | 2008-09 | https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf |
