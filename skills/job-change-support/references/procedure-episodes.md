# Episode procedure

Fits the user's stored episodes to one posting. The episodes are records in STAR order that two procedures of their own write: the organisation procedure records the frame of an episode, and the deep-dive procedure adds the layers of its actions and the other angles (Part 1). For one posting this procedure lists the employer's criteria and lets the user choose an episode for each. It writes notes to speak from for each choice, with a 本文 of about 90 seconds. It collects the questions that the company's interviews ask, links each one to the criteria and the episodes, and runs a mock interview on them. The parts of STAR keep the user's definitions:

```text
SITUATION（状況）：自身が置かれた状況や仕事内容を説明する。
TASK（タスク）：自身が達成しなければならなかった目標を説明する。
ACTION（アクション）：自身がどのような行動をとったのかを説明する。
RESULT（結果）：自身の行動の結果を説明する。
```

The procedure runs in the main session only, with no agent. No web tool therefore receives what the user says about their career. The questions of the company come from the company research, whose collectors receive the company's name and never the user's career. A script compares every figure and name of the record, of the notes and of the mock answers with the user's answers.

| Part | Input | Output |
|---|---|---|
| 1 Episode records | The user's 履歴書 and 職務経歴書 or chronology, and the user's answers. Two procedures of their own: `references/procedure-episode-organize.md` and `references/procedure-episode-deep-dive.md` | `career/map.json`, `episodes/candidates.md`, `episodes/{episode id}.answers.md`, `episodes/{episode id}.json` |
| 2 Criteria of one posting | `posting-check.json`, the newest research report, criteria the request states | The criteria table of the reply and of `talks/{posting id}/index.md` |
| 3 Notes for one posting | One stored episode and one criterion it answers | `talks/{posting id}/{NN}-{episode id}.md` |
| 4 Questions of one posting | `index.md`, the interview questions of the company research where a run exists, `references/interview-questions.md` | `talks/{posting id}/questions.md` |
| 5 Mock interview | `questions.md`, the records and the answers files, the answers the user speaks | `talks/{posting id}/mock/{YYYYMMDD}-{n}.md` |

The two procedures of Part 1 run alone when the request comes without a posting, and the stored episodes then serve any employer. Parts 2 and 3 run when the request gives a posting or a company. They send each criterion that has no stored episode to the organisation procedure, and each chosen episode that has no deep dive to the deep-dive procedure. Part 4 runs when the request asks for the questions of a posting's interview (「面接で聞かれる質問を調べて」), and Part 5 when it asks for a mock interview (「模擬面接をして」). Part 5 runs Part 4 first when the posting has no `questions.md`, and Part 4 runs Part 2 first when the posting has no `index.md`.

## Principles

1. **The user's words are the only source of an episode's facts.** They are the answers of the two episode interviews and the sentences of the user's own documents and memo that the answers file quotes. The record and the notes take each period, figure, role, name and result from the answers file. A value inferred beyond those words is asked as a question. A question states only the figures and names that the user has already said or that a document the user handed over holds. These are quoted word for word. Every fact in the answers file therefore comes from the user's own memory or the user's own documents.
2. **One full record, and the emphasis chosen per employer.** The answers file is the log of facts. The record is its index in STAR order, complete and in the order of events. The emphasis for one employer is chosen in Part 3, for one criterion at a time. The Hello Work pamphlet says the content to stress differs by the company applied to [hellowork]. Preparation helps through knowing the criteria the employer assesses [atic-2009, atic-2014].
3. **Parts 2 to 5 read stored files.** Their inputs are the answers files, the records, the posting check, the research run and the question catalog. The conversations of the two episode interviews are left out. They therefore give the same result in a new session. Part 5 adds the answers the user speaks in it.
4. **Scripts check the result.** `scripts/validate_episode.py` reports every figure and name of a record or a notes file that the answers lack. `scripts/check_mock.py` reports every figure and name in the mock answers of the user that the answers and the files of the target lack. The check of these files is these two scripts alone.
5. **The procedure prepares material and asks questions, and the user speaks.** Amazon advises against memorizing STAR answers [amazon-3tips]. Employers treat generated answers during an interview as grounds for disqualification [itpro]. The notes are lines to speak from, prepared before the interview. In the mock interview the user answers aloud without the notes.
6. **No rating.** No reply of this procedure rates an episode or an answer. It gives no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer. The review of a mock interview states what the records and the answers show. The user chooses the episode for each criterion, and the procedure quotes the sentences that show a criterion and proposes an order.
7. **Every question of the company has a source.** A question of Part 4 comes from the company's own pages, from interview reports on review sites or from the catalog of `references/interview-questions.md`, and the table names its source. A question that no source states is never added. The follow-up questions of Part 5 have the fixed wording of the deep-dive procedure.
8. **The answers are stored as the user gave them.** A salary is never asked for. The user's own answers may state one, and the files under `episodes/` and `talks/` keep them unchanged. These files stay in the main session.
9. **A reply is short.** Every reply follows Principles 8 and 9 of `SKILL.md`. It holds a conclusion of three lines at most and one file path. It also holds either one block of three questions at most or one request. An episode and a candidate are named by their content. The tables and notes are in the files. So are the review and the results of the checks. They are shown when the user asks for them. An episode of a shown table comes with its headline.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/episodes/{episode id}.answers.md` | The user's answers of the two episode interviews for one episode, unchanged | read here; written by the organisation and deep-dive procedures. Parts 3 and 5 append the answers they draw |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode. Specification `references/episode-format.md` | read here; written by the organisation and deep-dive procedures |
| `career-private/episodes/candidates.md` | The candidates: the pieces of work the user did in each job, one row each | read here; written by the organisation procedure |
| `career-private/career/sources/` | The user's documents and the standing memo. Passed to the validator when an answers file holds a quotation line | read here; written by the organisation procedure |
| `career-private/talks/{posting id}/index.md` | The criteria of one posting with their sources, and the episode chosen for each | main session |
| `career-private/talks/{posting id}/{NN}-{episode id}.md` | The notes of one episode for one criterion of that posting | main session |
| `career-private/talks/{posting id}/questions.md` | The questions of the company's interviews with their sources, what each confirms, and the criteria and the episodes linked to each | main session |
| `career-private/talks/{posting id}/mock/{YYYYMMDD}-{n}.md` | One mock interview: the questions, the user's answers as given, and the review | main session |
| `companies/{slug}/postings/{posting id}/posting-check.json` | The posting's terms and requirements. `references/posting-check-format.md` | read here; written by the posting check |
| `companies/{slug}/research/{YYYYMMDD}/report.md`, `report.ja.md` | The company research report and its Japanese translation | read here when a run exists; written by the company research |
| `companies/{slug}/research/{YYYYMMDD}/digests/SQ6.md` | The selection points of the company's pages and the questions of interview reports, each with its quote and its check | read here; written by the company research |

`{episode id}` is `e` plus three digits. `{NN}` is the two-digit row number of the criterion in `index.md`. One episode can answer several criteria, each from its own angle [amazon-8]. Each criterion therefore has its own notes file. `{n}` is the next free number of the mock interviews of that date.

In the commands below, `{CAREER}` = `{DATA_ROOT}/career-private/career`, `{EP}` = `{DATA_ROOT}/career-private/episodes` and `{TALK}` = `{DATA_ROOT}/career-private/talks/{posting id}`. `{POSTING}` = `{DATA_ROOT}/companies/{slug}/postings/{posting id}`, and `{RUN}` = the newest research run of the company.

## Part 1 Episode records

Part 1 is two procedures of their own. Each runs alone, on its own request, and both write the same record.

| Procedure | File | What it does | Request |
|---|---|---|---|
| Organisation | `references/procedure-episode-organize.md` | Reads the user's documents, builds the career map, takes stock of what the user did in each job and records the frame of one piece of work from one account | 「エピソードを整理したい」「経験の棚卸しをしたい」 |
| Deep dive | `references/procedure-episode-deep-dive.md` | Asks a stored episode in four rounds. The rounds cover the decisive action down four layers and the evidence of the result. Then come the judgement and the other actions | 「障害対応の自動化の件を深掘りして」「深掘りの続きをしたい」 |

Parts 2 to 5 read the records at whatever stage they are. The stage of every episode comes from one command:

```bash
python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json
```

## Part 2 Criteria of one posting

1. Identify the posting and its `posting-check.json` as item 1 of Step 1 and items 1 and 2 of Step 2 of `references/procedure-documents.md` do. A posting without a posting check gets one first (`references/procedure-posting-check.md`).
2. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `report.md`. Read `report.ja.md` for the Japanese wording when the run holds it. A company without a research run continues on the posting check and the request alone. The reply says that a company research adds the criteria the company states.
3. List the criteria with their source and their quoted wording:
   - `requirements_must` and `requirements_want` of the posting check (求人の必須要件, 求人の歓迎要件)
   - the philosophy, the 行動指針 and the 求める人物像 that the section `The company` of the report quotes (企業研究レポート)
   - criteria the request itself states, in the user's words (依頼文)
4. Read every record and answers file under `{EP}` from disk. Answer one question from the record for each criterion and each episode: does a sentence of the record show what the criterion names in the user's own case? Quote the sentence before the answer. The answer is YES only with a quoted sentence that describes the work or the conduct itself.
   - A criterion that names work, a skill or experience is shown by these fields. They are `role`, `task`, the `did` and the `detail` of an action and the angles `second_scene` and `own_part`.
   - A criterion that names conduct or a value is shown by these fields. They are the `reason`, the `basis` and the `obstacle` of an action, `constraints` together with the action taken under them, `lesson`, and the angles `others`, `alternatives` and `trigger`. The published scales rate the self-direction of an action and the difficulty it met [kaonavi, opm, tldv].
   - A criterion with no YES gets 0 件.
5. Order the episodes of each criterion by the number of quoted sentences. On a tie the newer `recorded_at` comes first. Write the proposal to `{TALK}/index.draft.md` in the form of item 8. It holds the first episode proposed for each criterion and its quoted sentences. Then reply with the path and one request: 「評価基準 {n} 件のうち {n} 件に、合うエピソードの案を付けました。変更したい評価基準や、エピソードを新しく用意したい評価基準があれば、その内容を教えてください。なければ「なし」とお答えください。一覧をここで見る場合は「一覧を表示して」と入力してください。」 The user chooses the episode for each criterion, or none.
6. Run the organisation procedure for each criterion with 0 件 that the user wants covered, by its section "An episode for one criterion" (`references/procedure-episode-organize.md`). It uses the theme `requirement` and that criterion, and it offers the candidates of `episodes/candidates.md` that have no record first.
7. A chosen episode whose record has `deep_dive` `null` holds the frame alone. Offer the deep dive in one AskUserQuestion that names the episode by its headline. Question: 「{headline}」はまだ深掘りしていません。メモを作る前に深掘りしますか？ Options: 結果を左右した行動だけ深掘りする／今の記録でメモを作る. The first option runs round 1 of `references/procedure-episode-deep-dive.md` for that episode and returns here.
8. Write the choices of the user into `{TALK}/index.md` and delete `{TALK}/index.draft.md`. `index.md` has this form:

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
  - 具体的な進め方: {detail}
  - 理由: {reason}
  - 判断の材料: {basis}
  - 困難と対処: {obstacle}

## 別の観点
- きっかけ: {answer of trigger}
- 前の状態・期間・人数: {answer of premise}
- 自分の貢献: {answer of own_part}
- 周囲の反応: {answer of others}
- 選ばなかった方法: {answer of alternatives}
- 別の場面: {answer of second_scene}
```

### The 本文 of about 90 seconds

- In the five blocks from SITUATION to 学び, a line that does not start with `- ` is a line of the 本文, and a line that starts with `- ` is a detail line. The 本文 is the answer the user gives first, and it takes about 90 seconds to say.
- Japanese is spoken at about 250 to 300 characters a minute [mynavi-26, crex-300, internshipguide]. The 本文 therefore holds 375 to 450 characters in all, counted without spaces. A STAR answer lasts one to two minutes by the guides [duke, mynavi-26].
- SITUATION and TASK take one sentence each, and more than half of the 本文 goes to ACTION [dice]. RESULT states the change with the figures of the record [amazon-tips, opm]. Every action of the record has a sentence in the 本文 of ACTION, in the record's order.
- The 本文 of each block opens with the content chosen for the criterion of the file. SITUATION opens with the circumstance that the criterion bears on. TASK opens with the goal or the constraint it bears on. ACTION opens with the action quoted for the criterion in Part 2. RESULT opens with what that action produced. The other content of the record follows in the record's order.
- A record too thin for 375 characters gets no wording that the answers lack. Ask the question of the field that runs short, in the wording of the organisation procedure for a field of the frame and of the deep-dive procedure for any other field. Append the answer to the answers file, update the record and validate it as Step 4 of `references/procedure-episode-deep-dive.md` does. Then write the notes again. A record with `deep_dive` `null` usually runs short in ACTION, and round 1 of the deep dive supplies the reasons. A 本文 over 450 characters moves its later sentences to detail lines.

### The material for follow-up questions

- The detail lines, 深掘り and 別の観点 serve follow-up questions [par, amazon-8]. An interviewer asks for more after a short answer and digs into what it leaves [cnbc].
- 深掘り holds one item per action of the record that has a layer with text, in the record's order. The item is the `did`, and its nested lines are 具体的な進め方, 理由, 判断の材料 and 困難と対処. A `null` layer leaves its line out. The section is left out when no action has a layer with text.
- 別の観点 holds one line per angle with an answer, labelled きっかけ, 前の状態・期間・人数, 自分の貢献, 周囲の反応, 選ばなかった方法 and 別の場面. The section is left out when no angle has an answer.

### Common rules

- The same episode told for another criterion is another file with another 本文. The record stays as it is.
- The notes write figures and names as the record has them. A `confidential` item is left out, and its `say_instead` wording takes its place where the record has one. The title follows the same rule: it is the headline with each `confidential` item replaced.
- A `null` field leaves its line out, and 学び is left out when `lesson` is `null`.
- When a later run changes the episode of a row, the new file takes the new name. The reply gives the earlier file, which stays in place.

Validate each file:

```bash
python {SKILL_DIR}/scripts/validate_episode.py {EP}/{episode id}.json --answers {EP}/{episode id}.answers.md --notes {TALK}/{NN}-{episode id}.md --target {POSTING}/posting-check.json --target {RUN}/report.md --target {RUN}/report.ja.md [--source {CAREER}/sources/{name}.md ...]
```

Pass each of the two report files that the run holds. Leave both out when the company has no run. Pass `--source` for every `.md` file under `{CAREER}/sources/`, the dated earlier versions included, when the answers file holds a quotation line.

| Result | Action |
|---|---|
| ERROR | Rewrite the line from the record and run the script again |
| WARN on a word from a target | Keep it where the line is about the company. Where the line is about the user's work, rewrite it from the record |
| PASS | Go to the reply |

Reply in Japanese, conclusion first, built from the files of this run:

1. The conclusion in three lines at most. The first line gives the count of the notes written and the count of the criteria. It also gives the count of the criteria left without an episode. A WARN on a word that comes from a target alone adds one line with the count of such items. So does a `not_recalled` field of an episode used.
2. The path of `{TALK}/index.md`. The notes lie beside it, one file for each criterion.
3. One request to say each 本文 aloud once with a timer and to change in the user's own words what runs long or short [dice].

Show the table of `index.md` and the notes when the user asks for them. The same holds for the WARN items and the `not_recalled` fields and the result of `validate_episode.py`.

## Part 4 Questions of one posting

A company sets its evaluation items from the 人物像 it seeks, defines each item as behaviour and prepares the questions for each item [j-net21, indeed-structured, wantedly-sowa, opm]. Part 4 follows that chain backwards. It collects the questions that the company's interviews ask and links each one to the criteria of `index.md` and to the episodes chosen for them.

1. Read `{TALK}/index.md`. A posting without it gets Part 2 first.
2. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `digests/SQ6.md`, and call it `{RUN}`. For a company with no such run, ask before anything starts, in one AskUserQuestion by `references/question-protocol.md`. A request that already states one of the two ways skips the question. Header: 質問の集め方. Question: 「{会社名}の面接で聞かれる質問は、まだ調べていません。どのように集めますか？」

   | Option | Description | What follows |
   |---|---|---|
   | 企業研究をして集める | エージェントを 6 件以上起動して会社を調べ、採用ページと選考体験記にある質問を集めます。 | Run the company research (`references/procedure-company-research.md`). Tell the user in one line that it has started. When its reply arrives, `{RUN}` is the new run. Go on at item 3 with all three sources |
   | 一般的な質問で表を作る | 中途採用の面接で一般的に聞かれる質問と、この求人の評価基準から表を作ります。 | Do not start any agent. No `{RUN}` exists. Go on at item 3 with the source 一般的な質問 alone, and take items 4 to 9 as they stand. The rows of the source 評価基準 come from item 5 |

   The new run may end without `digests/SQ6.md`. The digest of a new or a stored run may be empty. In both cases go on with the source 一般的な質問 alone. In each case where the table rests on the general questions, the reply says so in one line.
3. List the questions, one row each, from three sources:
   - **企業の採用ページ.** Each SQ6 item that quotes the company's own page on its selection: the steps, the points it says it looks at, and the questions it states.
   - **選考体験記.** Each question that interview reports on review sites state. Items that ask the same thing make one row. The row keeps the number of reports, the range of their dates, the stages and the jobs, and the evidence ids.
   - **一般的な質問.** Every question of `references/interview-questions.md`.

   A question that two sources state is one row that names both.
4. Write in 確かめること what the source states the question confirms. A point of the company's page keeps its own wording. A report on a review site states no intent, so its row takes the intent of the catalog question that asks the same, or 記載なし.
5. Write in 評価基準 the rows of `index.md` whose criterion the question or its 確かめること names, by their numbers. A question that names no criterion gets 対応なし. A criterion that no question names gets one row of its own, with the question 「{criterion} に関わるご経験を、具体的な出来事を 1 つ挙げて教えてください。」 and the source 評価基準.
6. Write in エピソード the episode that `index.md` gives for each criterion of the row. A criterion with 0 件 gives 0 件, and the reply offers the organisation procedure for it with the theme `requirement`. A catalog row that no criterion links to an episode, and whose テーマ the catalog gives, takes the newest stored episode of that theme. A theme with no stored episode gives 0 件, and the reply offers the organisation procedure for it with that theme.
7. A question about matters outside the job goes under 練習に使わない質問 with its source, and Part 5 leaves it out. These are the matters the guidance on fair hiring names: the 本籍, the family, the religion and the political view, and marriage or childbirth [j-net21].
8. Order the rows by the stages of `references/interview-questions.md`. Inside a stage, a row with more reports comes first, and the catalog order follows.
9. Write `{TALK}/questions.md` by `references/episode-format.md`.

Reply in Japanese in three lines at most. The lines give the count of the questions by source. They give the date of the research run used or state that the table rests on the general questions. They also give the count of the rows with 0 件. Then come the path of `questions.md` and one request. While a row has 0 件, the request is the offer of the organisation procedure for one of them. The offer names that row by its criterion or its theme. With no such row it is the mock interview: 「{会社名}の模擬面接をして」. The table and the questions left out of the practice are shown when the user asks for them.

## Part 5 Mock interview

The skill acts as the interviewer, and the user answers aloud without the notes.

1. Read `{TALK}/questions.md`. A posting without it gets Part 4 first.
2. Ask in a plain message which rows to practise, with the path of `questions.md`: 「練習する質問の番号か内容を答えてください。すべての質問を練習する場合は「すべて」と答えてください。質問の一覧をここで見る場合は「一覧を表示して」と入力してください。」
3. Send the briefing in one message: 「面接官として質問します。メモを見ずに声に出して答え、話した内容をそのまま入力してください。覚えていない点は「覚えていない」と答えてください。」
4. For each row chosen, in the order of the table:
   1. Ask the question in the row's wording, alone in one message, and wait for the answer.
   2. Append the question and the answer to the mock file as given.
   3. When the row has an episode, ask the follow-up questions on each action of that episode's record that the answer mentions, in the record's order. They are the layers `reason`, `basis` and `obstacle` in the wording of `references/procedure-episode-deep-dive.md`, each opened by the action in the user's words: 「{action} について伺います。」. A layer whose content the answer already holds is skipped. The angles `own_part`, `others`, `alternatives` and `second_scene` come after the actions, in the wording of the same file. Each follow-up is one message, and each answer is appended as given. A follow-up is asked whether or not the record holds an answer for it: the mock interview practises the answer, and the record is what the review compares it with.
   4. A row without an episode gets no follow-up question.

   The follow-up questions are those interviewers put after a STAR answer: the reason and the factor considered [opm, moneyforward], the difficulty and how it was overcome [kaonavi], the person's own part in the result [bi-morimoto, saponet-50], what the people around said [kaonavi-level], the options not chosen [gaishishukatsu] and a second scene [kaonavi].
5. After the last row, check the answers:

   ```bash
   python {SKILL_DIR}/scripts/check_mock.py {TALK}/mock/{YYYYMMDD}-{n}.md --answers {EP}/{episode id}.answers.md --target {POSTING}/posting-check.json --target {RUN}/report.md --target {RUN}/report.ja.md
   ```

   Pass `--answers` once for the answers file of every episode the rows used. Pass each report file that the run holds as a `--target`.
6. Write the review under `## ふり返り` at the end of the mock file, with these five parts:
   - **記録の回答にない項目.** Each item that `check_mock.py` lists, with its line. Ask the user in a plain message, one item at a time, whether it is a fact of the episode. A fact the user confirms is appended to the answers file, and the record is updated and validated as Step 4 of `references/procedure-episode-deep-dive.md` does. A confirmed answer to a follow-up that the record left open fills its field in the same way.
   - **触れなかった行動.** For each row with an episode, the actions of the record that the answer and the follow-up answers leave out.
   - **触れなかった部分.** For each row with an episode, the parts of STAR (状況, 目標, 行動, 結果) that the first answer has no sentence for.
   - **「私たち」と一般論.** The sentences of the answers whose subject is 「私たち」 alone, and the general statements and hypotheticals, quoted as the user said them.
   - **質問の出典と確かめること.** For each row, its source and its 確かめること from `questions.md`.

   The review holds no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer.

Reply in Japanese in three lines at most. The lines give the count of the questions practised. They give the count of the items under 記録の回答にない項目 and the count of the actions under 触れなかった行動. Then come the path of the mock file and one request. That file holds the review. While an item of 記録の回答にない項目 waits for the user, the request is the question on the first one. Otherwise it is the request that rewrites one answer: 「{質問}の答えを台本にして」. The review and the result of `check_mock.py` are shown when the user asks for them.

## Validation (validate_episode.py)

```
python validate_episode.py <episode.json> --answers <answers.md> [--notes <notes.md> [--target <file> ...]] [--source <file> ...] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL. The list of ERROR and WARN checks is in `references/episode-format.md`.

`--source` is optional and repeatable. It names a document file that the quotation lines of the answers file are compared with. A quote absent from every `--source` file is ERROR, and so is a quotation line with no `--source` given.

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
| `scripts/jc_config.py` | `--path career`, `--path episodes` and `--path talks` print the three directories |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stage of every episode and the candidates without a record. With `--map` it prints the headline of each record beside its id in the list by map row. Exit 0 listed, 2 unreadable directory |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--notes {notes} [--target {file} ...]] [--source {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |
| `scripts/check_mock.py` | `{mock} --answers {answers} [--answers ...] [--target {file} ...] [--json]`. Exit 0 no item, 1 items listed, 2 unreadable file |

## References

| File | Holds | Read at |
|---|---|---|
| `references/procedure-episode-organize.md` | The organisation procedure: the documents, the career map, the candidates and the frame of one episode | Part 1, and Part 2 for a criterion with 0 件 |
| `references/procedure-episode-deep-dive.md` | The deep-dive procedure: the four rounds on a stored record, and the wording of the follow-up questions | Part 1, Parts 2 and 3 for a record with `deep_dive` `null`, and Part 5 |
| `references/episode-format.md` | The record, the answers file, the notes file, the question table, the mock file and the checks of the two scripts | Parts 3, 4 and 5 |
| `references/interview-questions.md` | The common questions of mid-career interviews with their stages and intents | Part 4 |
| `references/posting-check-format.md` | `posting-check.json` and the requirement fields | Part 2 |
| `references/procedure-posting-check.md` | The posting check, run first when the posting has none | Part 2 |
| `references/procedure-company-research.md` | The layout of a research run, its report and the sub-question SQ6 on the interview | Parts 2 and 4 |
| `references/procedure-documents.md` | How a posting and its posting check are identified | Part 2 |
| `references/evidence-grading.md` | Grade D of one interview report | Part 4 |
| `references/pii-boundary.md` | That `career/`, `episodes/` and `talks/` stay in the main session | Every part |
| `references/question-protocol.md` | One question per AskUserQuestion call, and free text in plain messages | Parts 2, 4 and 5 |

## Sources

The rows from amazon-8 to opm were read on 2026-12-08 and 2026-12-10. The rows from saponet-50 to bi-morimoto were read on 2026-12-13. A date is the one the page or the paper states.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| amazon-8 | Amazon Japan (About Amazon) | Amazon採用担当者が語る、入社に至る優れた応募者が押さえている8つのポイント | 2025-06-04 | https://www.aboutamazon.jp/news/working-at-amazon/8-things-amazon-recruiters-say-top-job-candidates-do |
| amazon-tips | Amazon (About Amazon) | 11 Amazon interview tips from recruiters and hiring managers | 2024-02-06 | https://www.aboutamazon.com/news/workplace/recruiters-offer-their-best-tips-for-interviewing-at-amazon |
| amazon-3tips | Amazon (About Amazon) | An Amazon recruiting manager offers his 3 best tips for a successful job interview | 2024-01-26 | https://www.aboutamazon.com/news/workplace/amazon-interview-best-tips |
| tldv | tl;dv | tl;dr of Behavioral Interview Questions | undated page | https://tldv.io/blog/behavioral-interview-questions/ |
| kaonavi | カオナビ | コンピテンシー面接とは? 質問例と評価方法、手順、評価シート | 2026-08-13 | https://www.kaonavi.jp/dictionary/competency_mensetsu/ |
| kaonavi-level | カオナビ | コンピテンシー評価型面接とは? コンピテンシーレベル、質問例 | 2023-08-17 | https://www.kaonavi.jp/dictionary/competencyhyokagatamensetsu/ |
| moneyforward | マネーフォワード | コンピテンシー面接とは?導入メリットや質問手法を解説 | 2026-01-29 | https://biz.moneyforward.com/payroll/basic/112675/ |
| gaishishukatsu | 外資就活ドットコム | 【就活の逆説 第18回】面接官の「なんで?」5連発は、圧迫ではなく救済だった | 2026-09-02 | https://gaishishukatsu.com/archives/8744f61c5a86434aadbec00fe59caccc |
| atic-2009 | Human Performance | I Know What You Want to Know (short title) | 2009 | https://doi.org/10.1080/08959280903120295 |
| atic-2014 | Human Performance | The Ability to Identify Criteria (short title) | 2014 | https://doi.org/10.1080/08959285.2014.882927 |
| hellowork | Ministry of Health, Labour and Welfare / Hello Work | 職務経歴書の作り方 | 2019-08 | https://www.hellowork.mhlw.go.jp/doc/shokurekisho_pamphlet_202005.pdf |
| par | Indeed | A Definitive Guide to the PAR Method | undated page | https://www.indeed.com/career-advice/interviewing/par-method |
| itpro | ITPro | Amazon bans AI tools during job interviews | 2025 | https://www.itpro.com/business/careers-and-training/amazon-bans-ai-tools-during-job-interviews |
| crex-300 | CREX | 自己PR1分間の最適な文字数は300字 構成の作り方と例文5選 | 2025-11-30 | https://crexgroup.com/ja/shukatsu/interview/self-pr-1-minute-300-characters/ |
| mynavi-26 | マイナビ転職 | 面接の志望動機はどれぐらいの長さで話すと好印象?例文付きで解説 | 2025-03-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/26/ |
| internshipguide | インターンシップガイド | 長すぎも短すぎもダメ?面接での適切な質問回答時間とは | 2021-11-19 | https://internshipguide.jp/columns/view/interview-answer-length |
| duke | Duke University Career Hub | STAR Method for Responding to Interview Questions | undated page | https://careerhub.students.duke.edu/resources/star-method-for-responding-to-interview-questions/ |
| dice | Dice | Using the STAR Method to Ace Your Interview | 2024-01-03 | https://www.dice.com/career-advice/top-tech-career-questions-and-answers |
| cnbc | CNBC Make It | No. 1 interview tip from former Disney recruiter: 'Conciseness is key' | 2023-12-21 | https://www.cnbc.com/2023/12/21/number-one-interview-tip-from-former-disney-recruiter-conciseness-is-key.html |
| j-net21 | J-Net21（中小企業基盤整備機構） | 面接項目の設定のポイントを教えてください。 | undated page | https://j-net21.smrj.go.jp/qa/hr/Q0931.html |
| indeed-structured | Indeed Japan | 面接官による評価のばらつきを防ぐ「構造化面接」とは | undated page | https://jp.indeed.com/hire/c/info/what-is-a-structured-interview |
| wantedly-sowa | Wantedly (HirinGeek) | 「構造化面接」の実践方法。感覚頼りの選考から脱却するには?｜人材研究所 曽和 利光氏 | 2026-04-03 | https://www.wantedly.com/hiringeek/?p=15755 |
| opm | U.S. Office of Personnel Management | Structured Interviews: A Practical Guide | 2008-09 | https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf |
| saponet-50 | マイナビ HUMAN CAPITAL サポネット | 中途採用面接で聞くべき厳選質問集［50選］｜面接官の心得 | 2022-11-09 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_50-interview-questions_210611.html |
| bi-morimoto | Business Insider Japan | 採用面接でいい人材を見極められない…話を「盛る」応募者を判別できる質問の投げかけ方 | 2021-03-15 | https://www.businessinsider.jp/article/231062/ |
