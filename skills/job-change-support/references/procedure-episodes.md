# Episode procedure

Draws out episodes from the user's work in an interview and stores each one in STAR order. Each action of an episode is asked down four layers, and the whole episode is asked from three other angles. For one posting the procedure then lists the employer's criteria and lets the user choose an episode for each. It writes notes to speak from for each choice, with a 本文 of about 90 seconds. It collects the questions that the company's interviews ask, links each one to the criteria and the episodes, and runs a mock interview on them. The parts of STAR keep the user's definitions:

```text
SITUATION（状況）：自身が置かれた状況や仕事内容を説明する。
TASK（タスク）：自身が達成しなければならなかった目標を説明する。
ACTION（アクション）：自身がどのような行動をとったのかを説明する。
RESULT（結果）：自身の行動の結果を説明する。
```

The procedure runs in the main session only, with no agent. No web tool therefore receives what the user says about their career. The questions of the company come from the company research, whose collectors receive the company's name and never the user's career. A script compares every figure and name of the record, of the notes and of the mock answers with the user's answers.

| Part | Input | Output |
|---|---|---|
| 1 Episode interview | The user's answers | `episodes/{episode id}.answers.md`, `episodes/{episode id}.json` |
| 2 Criteria of one posting | `posting-check.json`, the newest research report, criteria the request states | The criteria table of the reply and of `talks/{posting id}/index.md` |
| 3 Notes for one posting | One stored episode and one criterion it answers | `talks/{posting id}/{NN}-{episode id}.md` |
| 4 Questions of one posting | `index.md`, the interview questions of the company research, `references/interview-questions.md` | `talks/{posting id}/questions.md` |
| 5 Mock interview | `questions.md`, the records and the answers files, the answers the user speaks | `talks/{posting id}/mock/{YYYYMMDD}-{n}.md` |

Part 1 runs alone when the request comes without a posting, and the stored episodes then serve any employer. Parts 2 and 3 run when the request gives a posting or a company. They send each criterion that has no stored episode back to Part 1. Part 4 runs when the request asks for the questions of a posting's interview (「面接で聞かれる質問を調べて」), and Part 5 when it asks for a mock interview (「模擬面接をして」). Part 5 runs Part 4 first when the posting has no `questions.md`, and Part 4 runs Part 2 first when the posting has no `index.md`.

## Principles

1. **The user's answers are the only source of an episode's facts.** The record and the notes take each period, figure, role, name and result from the answers file. A question states only the figures and names that the user has already said. Every fact in the answers file therefore comes from the user's own memory.
2. **One full record, and the emphasis chosen per employer.** The answers file is the log of facts. The record is its index in STAR order, complete and in the order of events. The emphasis for one employer is chosen in Part 3, for one criterion at a time. The Hello Work pamphlet says the content to stress differs by the company applied to [hellowork]. Preparation helps through knowing the criteria the employer assesses [atic-2009, atic-2014].
3. **Parts 2 to 5 read stored files.** Their inputs are the answers files, the records, the posting check, the research run and the question catalog. The conversation of Part 1 is left out. They therefore give the same result in a new session. Part 5 adds the answers the user speaks in it.
4. **Scripts check the result.** `scripts/validate_episode.py` reports every figure and name of a record or a notes file that the answers lack. `scripts/check_mock.py` reports every figure and name of the user's mock answers that the answers lack. The check of these files is these two scripts alone.
5. **The procedure prepares material and asks questions, and the user speaks.** Amazon advises against memorizing STAR answers [amazon-3tips]. Employers treat generated answers during an interview as grounds for disqualification [itpro]. The notes are lines to speak from, prepared before the interview. In the mock interview the user answers aloud without the notes.
6. **No rating.** No reply of this procedure rates an episode or an answer. It gives no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer. The review of a mock interview states what the records and the answers show. The user chooses the episode for each criterion, and the procedure quotes the sentences that show a criterion and proposes an order.
7. **Every question of the company has a source.** A question of Part 4 comes from the company's own pages, from interview reports on review sites or from the catalog of `references/interview-questions.md`, and the table names its source. A question that no source states is never added. The questions of Parts 1 and 5 have the fixed wording of this file.
8. **The answers are stored as the user gave them.** An employer name or a salary is never asked for. The user's own answers may state either, and the files under `episodes/` and `talks/` keep them unchanged. These files stay in the main session.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/episodes/{episode id}.answers.md` | The user's answers of one episode interview, unchanged, one answer per paragraph, in the order given. The question text is left out | main session |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode. Specification `references/episode-format.md` | main session |
| `career-private/talks/{posting id}/index.md` | The criteria of one posting with their sources, and the episode chosen for each | main session |
| `career-private/talks/{posting id}/{NN}-{episode id}.md` | The notes of one episode for one criterion of that posting | main session |
| `career-private/talks/{posting id}/questions.md` | The questions of the company's interviews with their sources, what each confirms, and the criteria and the episodes linked to each | main session |
| `career-private/talks/{posting id}/mock/{YYYYMMDD}-{n}.md` | One mock interview: the questions, the user's answers as given, and the review | main session |
| `companies/{slug}/postings/{posting id}/posting-check.json` | The posting's terms and requirements. `references/posting-check-format.md` | read here; written by the posting check |
| `companies/{slug}/research/{YYYYMMDD}/report.md`, `report.ja.md` | The company research report and its Japanese translation | read here when a run exists; written by the company research |
| `companies/{slug}/research/{YYYYMMDD}/digests/SQ6.md` | The selection points of the company's pages and the questions of interview reports, each with its quote and its check | read here; written by the company research |

`{episode id}` is `e` plus three digits, the next free number in `episodes/`. `{NN}` is the two-digit row number of the criterion in `index.md`. One episode can answer several criteria, each from its own angle [amazon-8]. Each criterion therefore has its own notes file. `{n}` is the next free number of the mock interviews of that date.

In the commands below, `{EP}` = `{DATA_ROOT}/career-private/episodes` and `{TALK}` = `{DATA_ROOT}/career-private/talks/{posting id}`. `{POSTING}` = `{DATA_ROOT}/companies/{slug}/postings/{posting id}`, and `{RUN}` = the newest research run of the company.

## Part 1 Episode interview

The questions of the episode interview are plain messages. AskUserQuestion carries the three choices: the theme, the unit of the questions and whether to record another episode. Each answer is appended to `{episode id}.answers.md` when it arrives, as the user wrote it.

Before Step 1, look in `{EP}` for an answers file that has no record beside it. When one exists, continue that episode. Ask Step 1 again and read the answers. The interview goes on at the first field they leave open. A paragraph that fits several fields, such as a 覚えていない after a block, leaves all of them open. Those fields are asked again.

### Single form and block form

The person interviewed chooses the unit of the questions in Step 1b.

- **Single form.** Each message holds one question, as `references/question-protocol.md` prescribes for an answer in free text. Steps 5 to 10 walk the table below one row at a time.
- **Block form.** Steps 5 to 10 go out as five messages. Each message gives its block name and lists the single questions of the block as numbered lines.

Steps 2 to 4 and Steps 11 to 13 are the same in both forms.

| Block | Field | Single question |
|---|---|---|
| 状況と役割 | `period`, `situation` | その出来事の時期と、チームの体制を教えてください。 |
| 状況と役割 | `role` | その中で、ご自身の担当と責任の範囲は何でしたか。 |
| 目標と制約 | `task` | そのとき達成すべき目標は何でしたか。 |
| 目標と制約 | `success_measure` | 目標の達成は、何で判定することになっていましたか。 |
| 目標と制約 | `constraints` | その仕事を難しくしていた制約や障害は何でしたか。 |
| 行動と理由 | `actions[].did` | {場面} では、ご自身は何をして、何を言い、何を考えましたか。 |
| 行動と理由 | `actions[].reason` | その方法を選んだ理由は何でしたか。 |
| 行動と理由 | `actions[].basis` | その方法に決めたとき、何を見て判断しましたか。 |
| 行動と理由 | `actions[].obstacle` | その行動の途中で最もうまくいかなかったことは何で、どう対処しましたか。 |
| 結果と学び | `result` | その行動の結果、何が変わりましたか。数値で表せるものは数値で教えてください。 |
| 結果と学び | `lesson` | この出来事から学んだことと、もう一度行うなら変える点を教えてください。 |
| 別の観点 | `angles[]`, `others` | その結果について、上司や同僚、相手は実際に何と言いましたか。 |
| 別の観点 | `angles[]`, `alternatives` | その出来事で取れたほかの方法は何で、なぜそれを選びませんでしたか。 |
| 別の観点 | `angles[]`, `second_scene` | 同じやり方を、ほかの仕事でも使った場面を 1 つ教えてください。 |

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
4. In 行動と理由, every scene of Step 4 needs one `did`. A scene without one gets the `did` question with that scene as `{場面}`. Every `did` then needs its three deeper layers, `reason`, `basis` and `obstacle`. Each layer still open gets its single question once, in the order of the table, with the scene named in the user's words before it. A layer still open after it stays `null`.
5. In 別の観点, each angle still open gets its single question once. An angle still open after it, or answered 覚えていない or 該当なし, keeps its element with `answer` set to `null`.

The single form ends each row the same way. Both forms therefore end with every nullable field either filled or listed in `not_recalled`, every layer of every action filled or `null`, and every angle filled or `null`. A question whose answer the earlier answers already hold is skipped, and its field takes that answer.

### The four layers of an action

Every action of the episode is asked down four layers, and each layer asks about the answer of the layer before it. The meaning of an action is captured only with all four.

| Layer | Field | What it asks | Source |
|---|---|---|---|
| 1 | `did` | What the user did, said and thought in the scene | [bei, kaonavi] |
| 2 | `reason` | Why the user chose that way | [moneyforward, kaonavi, indeed-reason] |
| 3 | `basis` | What the user looked at to decide: a figure, a record, a person's view | [opm] |
| 4 | `obstacle` | What went worst while the user carried it out, and how the user dealt with it | [kaonavi] |

- Interviewers dig into one episode with repeated questions to draw out the reasoning and the facts of an action [moneyforward, kaonavi-level]. A chain of such questions runs from the reason of a choice to the options compared [gaishishukatsu].
- The structured interview guide gives the most important factor considered as a probe of the action, and the circumstances and the outcome as probes of the other parts [opm].
- Each layer is asked once. An answer of 覚えていない, or an answer that adds no fact to the earlier answers, leaves the layer `null`, and the interview goes on with the next layer. The count of questions matters less than whether an answer adds new information [jokatsu]. Pressing for an answer invites a guess [ci-meta].

### The three angles

After the result and the lesson, the episode is asked from three other angles. Each angle is a recall cue of its own: a different cue recalls a different part of a complex event [ci-meta].

| Angle | `angle` | Source |
|---|---|---|
| 周囲の反応 | `others` | The competency interview asks what the people around said about the result [kaonavi-level]. Interviewers compare the candidate's view of themselves with the view of the people around them [hataractive] |
| 選ばなかった方法 | `alternatives` | A deep-dive compares the method used with the methods not chosen [jokatsu, gaishishukatsu] |
| 別の場面 | `second_scene` | The competency interview asks for a second scene to confirm that the behaviour recurs [kaonavi] |

The cognitive interview's instruction to take the perspective of other people is rarely used by police, and shortened versions of the interview leave it out [ci-meta]. The angle 周囲の反応 therefore asks what the people around actually said, as the user heard it, and never what they thought.

### Steps

| Step | What the main session does | Fixed wording |
|---|---|---|
| 1 Theme | Without a posting: one AskUserQuestion, with the themes that have no stored episode first. A theme the user writes through Other is recorded as `other`. Its wording goes into the answers file as the first answer. With a criterion from Part 2: the theme is `requirement`, and this question is skipped | 成功した仕事／失敗から学んだ仕事／最も難しかった仕事 |
| 1b Unit | One AskUserQuestion at the first episode of a session. Later episodes keep the answer | 1 問ずつ答える／5 つのまとまりで答える |
| 2 Briefing | One message before the lead question | 1 つの出来事について順に伺います。ご自身がしたことは「私は」で話してください。覚えていない点は「覚えていない」と答えてください。 |
| 3 Lead question | Asks for the top case of the theme, one event, with time to recall and concrete cues | The table of lead questions below |
| 4 First account | Headline and scenes, received with no question in between | その出来事に見出しを 1 行で付けてください。続けて、主な場面を 3〜5 個、起きた順に挙げてください。 |
| 5 Context | Period and team, then the user's own role | The rows of 状況と役割 |
| 6 Task | Goal, success measure, constraints | The rows of 目標と制約 |
| 7 Actions | Each scene in order, down the four layers: the action with its words and thoughts, the reason for the choice, what the user looked at to decide, and what went worst and how the user dealt with it | The rows of 行動と理由 |
| 8 Result | The change and its figures | The row of `result` |
| 9 Lesson | What the user learned and what the user changes next time | The row of `lesson` |
| 10 Angles | The three angles, in the order of the table | The rows of 別の観点 |
| 11 Confidential items | Names, amounts and unreleased matters, with the wording to use in their place | ここまでの話に、社外で話せない社名、金額、未公表の内容はありますか。ある場合は、その言葉と、代わりに使う言い方を教えてください。 |
| 12 Record | Writes the record and runs the validator. Shows the record and requests corrections | 違うところだけ教えてください。 |
| 13 Next | One AskUserQuestion: another theme or the end | 別のエピソードを記録する／終了する |

Lead questions of Step 3. Each one ends with the same second sentence: 案件、相手、時期を手がかりに、時間をかけて思い出してください。

| Theme | First sentence |
|---|---|
| `success` | これまでの仕事で、最も成果が大きかった出来事を 1 つ挙げてください。 |
| `failure` | これまでの仕事で、失敗から最も多くを学んだ出来事を 1 つ挙げてください。 |
| `hardest` | これまでの仕事で、最も難しかった出来事を 1 つ挙げてください。 |
| `requirement` | 応募先の評価基準「{criterion}」に最も近い仕事のうち、成果が最も大きかった出来事を 1 つ挙げてください。 |
| `other` | {the user's theme} の仕事のうち、成果が最も大きかった出来事を 1 つ挙げてください。 |

The sources behind the steps:

- The themes are the 成功談 and the 失敗談 that mid-career interviews in Japan ask for [mynavi]. The hardest work is the third theme because published rating scales rate the difficulty an action met [opm, tldv]. Interviews ask for the work the candidate is proud of, the largest failure and the hardest work, each with its own intent [mynavi-48].
- The briefing gives 「私は」 as the form to speak in and allows 覚えていない. The interview script of the Behavioral Event Interview gives the same instruction to the person interviewed [bei]. An instruction to report without guessing is a component of the cognitive interview [ci-meta].
- The lead question requests the top case, one event, with cues and time. Priming for the best case raised the consistency of answers to behaviour questions [bdi-priming]. Recruiters ask for one specific example [amazon-tips, ku], and concrete cues help the recall of one event [memory].
- The first account comes whole. The Behavioral Event Interview opens with a headline and the main scenes [bei]. The cognitive interview takes a free account before its questions [ci-review, ci-meta].
- Steps 5 to 10 follow the fields that the published guides give:
  - the context and the user's own part [ci-meta, opm, amazon-guide]
  - how success was judged [amazon-3tips]
  - the action in the first person with its reason [bei, opm, kaonavi], what the decision rested on [opm] and the difficulty met [kaonavi]
  - the result with figures [amazon-tips, opm, tldv]
  - the lesson [amazon-guide, opm]
  - the three angles of the section The three angles
- Steps 7 and 8 take the most questions. Candidates' own stories run thin on action and result [storytelling].
- Step 11 exists because recruiters warn against disclosing confidential matters of an employer [amazon-mistakes, crex].
- Step 13 offers another theme because a candidate brings several episodes to one interview [kaonavi, amazon-lp].

### Rules of the episode interview

- A read-back repeats the user's words.
- The probes in the table answer three faults. Each probe is used once per answer. They apply to block answers as they do to single answers.

  | Fault in the answer | Probe |
  |---|---|
  | The subject is 「私たち」 | 「私たち」のうち、ご自身がした部分はどれですか。 |
  | A general statement, or a hypothetical | そのとき実際にしたことを、1 つの場面で教えてください。 |

  The Behavioral Event Interview script holds both probes [bei]. The critical incident technique requests what happened in one incident [ecit].
- A layer of an action and an angle are questions about fields of their own. They are no repeat of a probe.
- A field answered with 覚えていない gets `null` and an entry in `not_recalled`. The episode interview then moves on. Pressing for an answer invites a guess [ci-meta]. In a field experiment of structured interviews, follow-up probes went with more faking [faking].
- The episode interview never requests the current employer's name or the current salary.

### Step 12 Record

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
   | WARN on a record of schema 1.0 | Ask the layers `basis` and `obstacle` of each action and the three angles, append the answers, and write the record as schema 1.1 |
   | PASS | Go on |

3. Show the record under the four STAR labels, 学び, 深掘り and 別の観点, and ask 「違うところだけ教えてください。」. A correction is appended to the answers file before the record changes. Then the script runs again. The script compares the record with the whole answers file. A value the user has corrected therefore still passes it. After a correction, show the changed fields again in the corrected wording. The user's reply confirms them.
4. The reply that closes Part 1 gives:
   - the record
   - the `not_recalled` fields, and the layers and the angles left `null`
   - the result line of the script
   - the two file paths

   It says that the notes and the mock interview for one posting can start in a new session. It gives requests such as 「{会社名} の面接に向けてエピソードを合わせて」 and 「{会社名} の模擬面接をして」 as examples.

## Part 2 Criteria of one posting

1. Identify the posting and its `posting-check.json` as item 1 of Step 1 and items 1 and 2 of Step 2 of `references/procedure-documents.md` do. A posting without a posting check gets one first (`references/procedure-posting-check.md`).
2. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `report.md`. Read `report.ja.md` for the Japanese wording when the run holds it. A company without a research run continues on the posting check and the request alone. The reply says that a company research adds the criteria the company states.
3. List the criteria with their source and their quoted wording:
   - `requirements_must` and `requirements_want` of the posting check (求人の必須要件, 求人の歓迎要件)
   - the philosophy, the 行動指針 and the 求める人物像 that the section `The company` of the report quotes (企業研究レポート)
   - criteria the request itself states, in the user's words (依頼文)
4. Read every record and answers file under `{EP}` from disk. Answer one question from the record for each criterion and each episode: does a sentence of the record show what the criterion names in the user's own case? Quote the sentence before the answer. The answer is YES only with a quoted sentence that describes the work or the conduct itself.
   - A criterion that names work, a skill or experience is shown by these fields. They are `role`, `task`, the `did` of an action and the angle `second_scene`.
   - A criterion that names conduct or a value is shown by these fields. They are the `reason`, the `basis` and the `obstacle` of an action, `constraints` together with the action taken under them, `lesson`, and the angles `others` and `alternatives`. The published scales rate the self-direction of an action and the difficulty it met [kaonavi, opm, tldv].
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
{本文}
- {detail line}

## TASK（タスク）
## ACTION（アクション）
## RESULT（結果）
## 学び

## 深掘り
- {the did of action 1}
  - 理由: {reason}
  - 判断の材料: {basis}
  - 困難と対処: {obstacle}

## 別の観点
- 周囲の反応: {answer of others}
- 選ばなかった方法: {answer of alternatives}
- 別の場面: {answer of second_scene}
```

### The 本文 of about 90 seconds

- In the five blocks from SITUATION to 学び, a line that does not start with `- ` is a line of the 本文, and a line that starts with `- ` is a detail line. The 本文 is the answer the user gives first, and it takes about 90 seconds to say.
- Japanese is spoken at about 250 to 300 characters a minute [mynavi-26, crex-300, internshipguide]. The 本文 therefore holds 375 to 450 characters in all, counted without spaces. A STAR answer lasts one to two minutes by the guides [duke, mynavi-26].
- SITUATION and TASK take one sentence each, and more than half of the 本文 goes to ACTION [dice]. RESULT states the change with the figures of the record [amazon-tips, opm]. Every action of the record has a sentence in the 本文 of ACTION, in the record's order.
- The 本文 of each block opens with the content chosen for the criterion of the file. SITUATION opens with the circumstance that the criterion bears on. TASK opens with the goal or the constraint it bears on. ACTION opens with the action quoted for the criterion in Part 2. RESULT opens with what that action produced. The other content of the record follows in the record's order.
- A record too thin for 375 characters gets no wording that the answers lack. Ask the single question of Part 1 for the field that runs short, append the answer to the answers file, update the record and validate it as Step 12 of Part 1 does. Then write the notes again. A 本文 over 450 characters moves its later sentences to detail lines.

### The material for follow-up questions

- The detail lines, 深掘り and 別の観点 serve follow-up questions [par, amazon-8]. An interviewer asks for more after a short answer and digs into what it leaves [cnbc].
- 深掘り holds one item per action of the record, in the record's order. The item is the `did`, and its nested lines are 理由, 判断の材料 and 困難と対処. A `null` layer leaves its line out.
- 別の観点 holds one line per angle with an answer, labelled 周囲の反応, 選ばなかった方法 and 別の場面. The section is left out when every angle is `null`.

### Common rules

- The same episode told for another criterion is another file with another 本文. The record stays as it is.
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
5. One line asking the user to say each 本文 aloud once with a timer, and to change in their own words what runs long or short [dice].

## Part 4 Questions of one posting

A company sets its evaluation items from the 人物像 it seeks, defines each item as behaviour and prepares the questions for each item [j-net21, indeed-structured, wantedly-sowa, opm]. Part 4 follows that chain backwards. It collects the questions that the company's interviews ask and links each one to the criteria of `index.md` and to the episodes chosen for them.

1. Read `{TALK}/index.md`. A posting without it gets Part 2 first.
2. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `digests/SQ6.md`, and call it `{RUN}`. A company with no such run gets a new company research (`references/procedure-company-research.md`). Tell the user in one line that it has started, and go on when its reply arrives. When the digest holds no item, go on with the catalog alone, and the reply says so.
3. List the questions, one row each, from three sources:
   - **企業の採用ページ.** Each SQ6 item that quotes the company's own page on its selection: the steps, the points it says it looks at, and the questions it states.
   - **選考体験記.** Each question that interview reports on review sites state. Items that ask the same thing make one row. The row keeps the number of reports, the range of their dates, the stages and the jobs, and the evidence ids.
   - **一般的な質問.** Every question of `references/interview-questions.md`.

   A question that two sources state is one row that names both.
4. Write in 確かめること what the source states the question confirms. A point of the company's page keeps its own wording. A report on a review site states no intent, so its row takes the intent of the catalog question that asks the same, or 記載なし.
5. Write in 評価基準 the rows of `index.md` whose criterion the question or its 確かめること names, by their numbers. A question that names no criterion gets 対応なし. A criterion that no question names gets one row of its own, with the question 「{criterion} に関わるご経験を、具体的な出来事を 1 つ挙げて教えてください。」 and the source 評価基準.
6. Write in エピソード the episode that `index.md` gives for each criterion of the row. A criterion with 0 件 gives 0 件, and the reply offers Part 1 for it with the theme `requirement`. A catalog row that no criterion links to an episode, and whose テーマ the catalog gives, takes the newest stored episode of that theme. A theme with no stored episode gives 0 件, and the reply offers Part 1 for it with that theme.
7. A question about matters outside the job goes under 練習に使わない質問 with its source, and Part 5 leaves it out. These are the matters the guidance on fair hiring names: the 本籍, the family, the religion and the political view, and marriage or childbirth [j-net21].
8. Order the rows by the stages of `references/interview-questions.md`. Inside a stage, a row with more reports comes first, and the catalog order follows.
9. Write `{TALK}/questions.md` by `references/episode-format.md`.

Reply in Japanese: the table, the questions left out of the practice, the research run used, and the path of the file.

## Part 5 Mock interview

The skill acts as the interviewer, and the user answers aloud without the notes.

1. Read `{TALK}/questions.md`. A posting without it gets Part 4 first.
2. Ask in a plain message which rows to practise: 「練習する質問の番号を答えてください。すべての質問を練習する場合は「すべて」と答えてください。」
3. Send the briefing in one message: 「面接官として質問します。メモを見ずに声に出して答え、話した内容をそのまま入力してください。覚えていない点は「覚えていない」と答えてください。」
4. For each row chosen, in the order of the table:
   1. Ask the question in the row's wording, alone in one message, and wait for the answer.
   2. Append the question and the answer to the mock file as given.
   3. When the row has an episode, ask the follow-up questions on each action of that episode's record that the answer mentions, in the record's order. They are the layers `reason`, `basis` and `obstacle` in the wording of Part 1, each opened by the action in the user's words: 「{action} について伺います。」. A layer whose content the answer already holds is skipped. The three angles of Part 1 come after the actions. Each follow-up is one message, and each answer is appended as given.
   4. A row without an episode gets no follow-up question.

   The follow-up questions are those interviewers put after a STAR answer: the reason and the factor considered [opm, moneyforward], the difficulty and how it was overcome [kaonavi], what the people around said [kaonavi-level], the options not chosen [gaishishukatsu] and a second scene [kaonavi].
5. After the last row, check the answers:

   ```bash
   python {SKILL_DIR}/scripts/check_mock.py {TALK}/mock/{YYYYMMDD}-{n}.md --answers {EP}/{episode id}.answers.md --target {POSTING}/posting-check.json --target {RUN}/report.md --target {RUN}/report.ja.md
   ```

   Pass `--answers` once for the answers file of every episode the rows used. Pass each report file that the run holds as a `--target`.
6. Write the review under `## ふり返り` at the end of the mock file, with these five parts:
   - **記録の回答にない項目.** Each item that `check_mock.py` lists, with its line. Ask the user in a plain message, one item at a time, whether it is a fact of the episode. A fact the user confirms is appended to the answers file, and the record is updated and validated as Step 12 of Part 1 does.
   - **触れなかった行動.** For each row with an episode, the actions of the record that the answer and the follow-up answers leave out.
   - **触れなかった部分.** For each row with an episode, the parts of STAR (状況, 目標, 行動, 結果) that the first answer has no sentence for.
   - **「私たち」と一般論.** The sentences of the answers whose subject is 「私たち」 alone, and the general statements and hypotheticals, quoted as the user said them.
   - **質問の出典と確かめること.** For each row, its source and its 確かめること from `questions.md`.

   The review holds no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer.

Reply in Japanese: the review, the result line of `check_mock.py`, and the path of the mock file.

## Validation (validate_episode.py)

```
python validate_episode.py <episode.json> --answers <answers.md> [--notes <notes.md> [--target <file> ...]] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL. The list of ERROR and WARN checks is in `references/episode-format.md`.

The script compares four kinds of items with the answers: figures, Latin words, katakana words and names. These are the career facts, and they stay at ERROR, as in `scripts/validate_document.py`. Kanji and hiragana wording, the order of the sentences and the 文体 are free.

`--target` is optional and repeatable. With no `--target`, the notes are compared with the answers alone. A `--target` path that cannot be read is ERROR, and so is `--target` given without `--notes`.

The fixed `## ` headings of a notes file, in order. The first four are the user's own labels, and the last three are optional.

| Heading |
|---|
| `SITUATION（状況）` |
| `TASK（タスク）` |
| `ACTION（アクション）` |
| `RESULT（結果）` |
| `学び` |
| `深掘り` |
| `別の観点` |

The words of the criterion line belong to the employer. The first line that opens with `応募先の評価基準:` before the first heading is therefore left out of the comparison.

## Check of the mock answers (check_mock.py)

```
python check_mock.py <mock.md> --answers <answers.md> [--answers <answers.md> ...] [--target <file> ...] [--json]
```

The script reads the lines of the mock file that start with `>`, which are the user's answers. It reports each figure, Latin word, katakana word and name of those lines that every answers file lacks. An item that a target file holds is left out, because it is about the company. Exit code 0 means no such item, 1 means one or more, and 2 a file that cannot be read.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path episodes` and `--path talks` print the two directories |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--notes {notes} [--target {file} ...]] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |
| `scripts/check_mock.py` | `{mock} --answers {answers} [--answers ...] [--target {file} ...] [--json]`. Exit 0 no item, 1 items listed, 2 unreadable file |

## References

| File | Holds | Read at |
|---|---|---|
| `references/episode-format.md` | The record, the answers file, the notes file, the question table, the mock file and the checks of the two scripts | Parts 1, 3, 4 and 5 |
| `references/interview-questions.md` | The common questions of mid-career interviews with their stages and intents | Part 4 |
| `references/posting-check-format.md` | `posting-check.json` and the requirement fields | Part 2 |
| `references/procedure-posting-check.md` | The posting check, run first when the posting has none | Part 2 |
| `references/procedure-company-research.md` | The layout of a research run, its report and the sub-question SQ6 on the interview | Parts 2 and 4 |
| `references/procedure-documents.md` | How a posting and its posting check are identified | Part 2 |
| `references/evidence-grading.md` | Grade D of one interview report | Part 4 |
| `references/pii-boundary.md` | That `episodes/` and `talks/` stay in the main session | Every part |
| `references/question-protocol.md` | One question per AskUserQuestion call, free text in plain messages, and the block form | Parts 1 and 5 |

## Sources

Read on 2026-12-08 and 2026-12-10. A date is the one the page or the paper states.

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
| kaonavi | カオナビ | コンピテンシー面接とは? 質問例と評価方法、手順、評価シート | 2026-08-13 | https://www.kaonavi.jp/dictionary/competency_mensetsu/ |
| kaonavi-level | カオナビ | コンピテンシー評価型面接とは? コンピテンシーレベル、質問例 | 2023-08-17 | https://www.kaonavi.jp/dictionary/competencyhyokagatamensetsu/ |
| moneyforward | マネーフォワード | コンピテンシー面接とは?導入メリットや質問手法を解説 | 2026-01-29 | https://biz.moneyforward.com/payroll/basic/112675/ |
| indeed-reason | Indeed Japan | ただ質問するだけではダメ? 面接で候補者の本質を見抜く2つのテクニック | undated page | https://jp.indeed.com/求人広告/c/info/two-techniques-for-identifying-a-candidates-true-nature-in-an-interview |
| gaishishukatsu | 外資就活ドットコム | 【就活の逆説 第18回】面接官の「なんで?」5連発は、圧迫ではなく救済だった | 2026-09-02 | https://gaishishukatsu.com/archives/8744f61c5a86434aadbec00fe59caccc |
| jokatsu | ジョーカツ | 【実際のESなど6件】自己分析 深掘りの質問と手順｜過去経験から強みを探す方法 | 2026-10-10 | https://jo-katsu.com/campus/303849/ |
| hataractive | ハタラクティブ | 面接で「周りからどう思われているか」と聞く意図や回答方法を解説 | 2025-02-07 | https://hataractive.jp/useful/1981 |
| storytelling | Journal of Business and Psychology | Storytelling in the Selection Interview? How Applicants Respond to Past Behavior Questions | 2014 | https://link.springer.com/article/10.1007/s10869-014-9350-0 |
| atic-2009 | Human Performance | I Know What You Want to Know (short title) | 2009 | https://doi.org/10.1080/08959280903120295 |
| atic-2014 | Human Performance | The Ability to Identify Criteria (short title) | 2014 | https://doi.org/10.1080/08959285.2014.882927 |
| hellowork | Ministry of Health, Labour and Welfare / Hello Work | 職務経歴書の作り方 | 2019-08 | https://www.hellowork.mhlw.go.jp/doc/shokurekisho_pamphlet_202005.pdf |
| par | Indeed | A Definitive Guide to the PAR Method | undated page | https://www.indeed.com/career-advice/interviewing/par-method |
| itpro | ITPro | Amazon bans AI tools during job interviews | 2025 | https://www.itpro.com/business/careers-and-training/amazon-bans-ai-tools-during-job-interviews |
| crex | CREX | 転職活動の守秘義務はどこまで?面接で話していいことの具体例 | undated page | https://crexgroup.com/ja/tenshoku/career-preparation/jjob-change-confidentiality-guide/ |
| crex-300 | CREX | 自己PR1分間の最適な文字数は300字 構成の作り方と例文5選 | 2025-11-30 | https://crexgroup.com/ja/shukatsu/interview/self-pr-1-minute-300-characters/ |
| mynavi-26 | マイナビ転職 | 面接の志望動機はどれぐらいの長さで話すと好印象?例文付きで解説 | 2025-03-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/26/ |
| mynavi-48 | マイナビ転職 | 転職面接で必ず聞かれる5つの質問と回答例 | 2026-07-07 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/48/ |
| internshipguide | インターンシップガイド | 長すぎも短すぎもダメ?面接での適切な質問回答時間とは | 2021-11-19 | https://internshipguide.jp/columns/view/interview-answer-length |
| duke | Duke University Career Hub | STAR Method for Responding to Interview Questions | undated page | https://careerhub.students.duke.edu/resources/star-method-for-responding-to-interview-questions/ |
| dice | Dice | Using the STAR Method to Ace Your Interview | 2024-01-03 | https://www.dice.com/career-advice/top-tech-career-questions-and-answers |
| cnbc | CNBC Make It | No. 1 interview tip from former Disney recruiter: 'Conciseness is key' | 2023-12-21 | https://www.cnbc.com/2023/12/21/number-one-interview-tip-from-former-disney-recruiter-conciseness-is-key.html |
| j-net21 | J-Net21（中小企業基盤整備機構） | 面接項目の設定のポイントを教えてください。 | undated page | https://j-net21.smrj.go.jp/qa/hr/Q0931.html |
| indeed-structured | Indeed Japan | 面接官による評価のばらつきを防ぐ「構造化面接」とは | undated page | https://jp.indeed.com/hire/c/info/what-is-a-structured-interview |
| wantedly-sowa | Wantedly (HirinGeek) | 「構造化面接」の実践方法。感覚頼りの選考から脱却するには?｜人材研究所 曽和 利光氏 | 2026-04-03 | https://www.wantedly.com/hiringeek/?p=15755 |
| faking | Purdue University | Essays on faking in the employment interview | 2005 | https://docs.lib.purdue.edu/dissertations/AAI3210738 |
| mynavi | マイナビエージェント | 中途採用・転職面接の質問と回答例まとめ | 2026-01-08 | https://mynavi-agent.jp/knowhow/career_interview/ |
| opm | U.S. Office of Personnel Management | Structured Interviews: A Practical Guide | 2008-09 | https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf |
