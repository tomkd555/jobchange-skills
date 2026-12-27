# Episode organisation procedure

Reads the user's 履歴書 and 職務経歴書 and standing memo. From them it builds the career map of the jobs and projects that they name. The documents hold an outline of each job. The procedure therefore takes stock of one job at a time. It lists the pieces of work the user did in that job, one line each. It starts from the sentences of the documents and the lines of the memo. Then it goes on to the work they leave out. Each line is a candidate for an episode. The procedure then records one candidate at a time in STAR order. The record is made from one account in the user's own words. It also uses what the documents and the memo state about the candidate. Questions cover what these leave open. The record holds the frame of the episode. The frame gives the period and the situation of that one piece of work. It gives the role and the goal as well. The actions and the result complete it. The deep-dive procedure (`references/procedure-episode-deep-dive.md`) holds the questions on the reasons, the evidence and the other angles. It runs later on a stored record. The parts of STAR keep the user's definitions:

```text
SITUATION（状況）：自身が置かれた状況や仕事内容を説明する。
TASK（タスク）：自身が達成しなければならなかった目標を説明する。
ACTION（アクション）：自身がどのような行動をとったのかを説明する。
RESULT（結果）：自身の行動の結果を説明する。
```

The procedure runs in the main session only, with no agent. No web tool therefore receives what the user says about their career. Scripts compare every quote of the career map with its source and every figure and name of a record with the user's answers.

| Step | What the user does | Output |
|---|---|---|
| 0 Documents | Hands over the documents once and corrects the map | `career/sources/`, `career/map.json` |
| 1 Inventory | Lists what they did in one job, one line for each piece of work | `episodes/candidates.md` |
| 2 Choice | Reads which candidate comes next, and names another one to change it | |
| 3 Account | Tells that piece of work once, from start to end | `episodes/{episode id}.answers.md` |
| 4 Open fields | Answers what the account, the documents and the memo leave open, five questions at most | The same file |
| 5 Record | Reads the record and corrects it | `episodes/{episode id}.json` |
| 6 Next | Goes on with the next candidate, or enters 中断 to stop | |

Step 0 runs once. Step 1 runs once for each job and again on request. Steps 2 to 6 run once per episode. For one job the user answers one message of the inventory. For one episode the user writes one account, answers five questions at most and reads one record.

## Principles

1. **The user's words are the only source of an episode's facts.** They are the user's account and answers and the sentences of the user's own documents and memo that bear on the episode. The candidate's own sentence is recorded without a question. So is the period quotation in the map row of the candidate. Each is appended to the answers file as a quotation line. The field is then filled from it. This is the exception to Principle 3. The record takes each period, figure, role, name and result from the answers file. A value inferred beyond those words is asked as a question. A question states only the figures and names that the user has already said or that a document the user handed over holds. These are quoted word for word.
2. **The documents are an outline.** A 職務経歴書 keeps to about two A4 pages, and its 職務要約 is the あらすじ of the document [mynavi-pages]. The work that a person writes out in a キャリアの棚卸し does not all go into the 職務経歴書 [bi-tanaoroshi]: the person picks from it the experience that fits the industry and the job applied for [ragent-tanaoroshi]. Interviewers also ask about matters that the documents leave out [rds-tanaoroshi]. The career map therefore shows what the documents state, and it never stands for all that the user did. No message calls the content of the documents complete, with words such as すべて, 全部 or 以上です. Step 1 asks for the work the documents leave out.
3. **One episode holds one piece of work.** A job or a project is the place of many pieces of work. Each of them can be an episode. A record holds one piece of work with a goal and a result of its own. Its situation and goal are those of that piece of work. So are its actions and its result. A sentence about the whole job is context and fills no field. The one exception is the period quotation of the map row. It fills `period`, since the piece of work happened within that period. Recruiters ask for one specific example [amazon-tips, ku]. The guides to the 棚卸し tell the person to write out the mission and the situation at the time for one episode. They also ask for the problem, the action taken and the result [ragent-tanaoroshi].
4. **The employer is no work.** A line that describes the employer, a line of joining, assignment or promotion, and a sentence that sums up several jobs go into `context` of the career map (`references/career-map-format.md`). They get no row, no candidate and no cue line. The company outline of a 職務経歴書 gives the 事業内容, the 設立, the 資本金, the 売上高 and the 従業員数 of the employer [ragent-company].
5. **The frame first, the depth later.** This procedure records the frame of an episode and stops. The deep dive is a second pass over the same event at a later time. The Critical Decision Method takes the person's own account of one incident first, with few questions, and uses it as the frame of the sweeps that follow [cdm]. A second interview brought back details that the first one lacked [odinot-2013]. Interviewers say that a candidate's own account usually holds the problem, the measure taken and the result, and that the rest has to be asked for [bizreach-sowa]. The frame is what the account holds.
6. **The account first, the open fields second.** The user tells the event once without interruption. The questions that follow cover only the fields left open by the account and by the documents and memo. A free account before the questions is a known order. The cognitive interview and the Behavioral Event Interview use it [ci-review, ci-meta, bei]. The guidance for interviews of witnesses follows the same order [abe].
7. **Every piece of work, one line each.** A candidate costs the user one line. Step 1 takes stock of one job at a time and collects every piece of work in it through questions. Supporting work is included. The guides to the 棚卸し tell the person to write out each 業務 in detail and to include all work done in a supporting part [bi-tanaoroshi]. The list shows what the job held before any one piece of work takes time. The procedure takes the candidates in the order of the list and says in one line which one comes next. The user changes the order at any time by saying so.
8. **Every step leaves a stored result.** Each answer is appended to a file when it arrives. The user can stop at any message, and a later session goes on from the files. A record of the frame is of use on its own: the notes for a posting can be written from it. When a long questionnaire was split into two parts, only half of the people invited to the second part completed it [andreadis-2020].
9. **Scripts check the result.** `scripts/validate_career_map.py` compares each quote of the career map with its source and reports a line about the employer that sits in a row. `scripts/validate_episode.py` reports every figure and name of a record that the answers lack. `scripts/episode_status.py` lists the stage of every episode, the jobs whose inventory holds no line of the user and the records that cover a whole job. The check of these files is these scripts alone.
10. **Rating is outside this procedure.** No reply of this procedure rates a candidate, an episode or an answer. A reply does not give a score or a grade. It does not judge good or bad. It does not give a model answer. The order of the candidates is the order of the list, and it states no preference.
11. **The answers are stored as the user gave them.** A salary is never asked for. The user's own answers, documents and memo may state one. The files under `career/` and `episodes/` keep them unchanged. These files stay in the main session.
12. **A reply is short.** Every reply follows Principles 8 and 9 of `SKILL.md`. It holds a conclusion of three lines at most and one file path. It also holds either one block of three questions at most or one request. An episode, a candidate and a row of the map are named by their content. The limit leaves out what the user checks. That is the list of the career rows (Step 0d) and the record (Step 5). It is also the lines of the documents and the memo shown for the inventory (Step 1).

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/career/sources/resume.md` | The text of the 履歴書 the user handed over, unchanged | main session |
| `career-private/career/sources/cv.md` | The text of the 職務経歴書, unchanged | main session |
| `career-private/career/sources/chronology.md` | The user's chronology in bullet points, and each addition or correction to the map, appended as the user wrote it | main session |
| `career-private/career/sources/memo.md` | The standing memo holds what the user wrote about their work, unchanged. A memo handed over later is appended to it | main session |
| `career-private/career/sources/{name}.{YYYYMMDD}.md` | An earlier version of a document, kept so that quotations confirmed from it still resolve | main session |
| `career-private/career/map.json` | The career map. Specification `references/career-map-format.md` | main session |
| `career-private/episodes/candidates.md` | The inventory of the user's work, with one row per piece of work. Each row gives the line unchanged and its source (the user, the memo or a document). It also holds the map row and the episode recorded from it. Specification `references/episode-format.md` | main session |
| `career-private/episodes/{episode id}.answers.md` | The user's account and answers for one episode, unchanged, one answer per paragraph, in the order given. A line of the form `> {書類名}: {quote}` quotes a sentence of a document or of the memo that the record takes a value from. The question text is left out | main session |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode, schema 1.3 with `deep_dive` `null`. Specification `references/episode-format.md` | main session |

`{episode id}` is `e` plus three digits, the next free number in `episodes/`. A candidate id is `k` plus two digits or more, the next free number in `candidates.md`: `k100` follows `k99`.

The inputs of Step 0 are pasted text, `.txt`, `.md` and `.docx` files. `scripts/docx_text.py` turns a `.docx` file into text. A `.pdf` file gets a reply that requests the Word file or the pasted text. The folder `career/` is personal information, read and written by the main session alone. The documents and the memo may state the current salary. They are stored as given. The procedure never requests the salary.

In the commands below, `{CAREER}` = `{DATA_ROOT}/career-private/career` and `{EP}` = `{DATA_ROOT}/career-private/episodes`.

## Before the first question

1. Read `references/episode-interview-rules.md`. It holds the rules both episode interviews share: the answers 覚えていない, あとで and 中断, the unit of the questions, the two probes and how an answer is stored.
2. Run the status script and read its output:

   ```bash
   python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json
   ```

   Leave `--map` out while `{CAREER}/map.json` is absent.
3. An episode the script lists under 聞き取り中 has an answers file and no record. Continue it first: see "Resuming" below. The message names it by the candidate's line, the first paragraph of its answers file.
4. Step 0 runs when `{CAREER}/map.json` is absent and when the user hands over a new document or a memo about their work. A map of schema 1.0 is rebuilt by Steps 0c and 0d because its rows may hold lines about the employer. The map is rebuilt in the same way when `{CAREER}/sources/memo.md` exists and `sources` of the map lacks `memo`.
5. Otherwise start at Step 1. Take the job the request specifies or a job that the script marks 洗い出し前. Start at Step 2 in any of these cases:
   - the request specifies a candidate
   - it asks to go on with the candidates that have no record
   - no job is marked 洗い出し前
6. A record that the script marks 仕事全体をまとめた記録 covers a whole job. See "A record of a whole job" below before any other step for that job.

## Step 0 Documents and the career map

| Step | What the main session does | Fixed wording |
|---|---|---|
| 0a Documents | One AskUserQuestion. It is skipped for a request that already hands over a document or a memo about the user's work. A request that says none exists skips it too | 書類を渡す／書類なしで始める |
| 0b Intake | With documents: the user gets one plain message that requests them. Each text is stored unchanged under `{CAREER}/sources/` as `resume.md` and `cv.md`. The user may hand over a new version of a document that `{CAREER}/sources/` already holds. The stored file is then first renamed to `{name}.{YYYYMMDD}.md` (the date of the rename; a second rename on one day adds `-2`). The new text is stored as `{name}.md`. The map is then rebuilt from the current files `resume.md`, `cv.md`, `chronology.md` and `memo.md`. A stored answers file keeps quotations of the earlier wording. The earlier file lets `validate_episode.py` still find them. A memo that the user wrote about their work is stored unchanged as `memo.md`. A memo handed over later is appended to the end of that file. Earlier lines therefore keep their numbers. The map is then rebuilt. Without documents: the user gets one plain message that requests the chronology, stored as `chronology.md`. A memo that states the jobs takes the place of this message | 履歴書と職務経歴書のファイルパスを教えてください。お仕事について書いたメモがあれば、あわせてお送りください。本文をそのまま貼り付けていただいても構いません。Word（.docx）、テキスト、Markdown 形式に対応しています。／これまでのお仕事を、時期と担当業務・案件ごとに、古い順に箇条書きで教えてください。 |
| 0c Map | Writes `{CAREER}/map.json` as schema 1.1 by `references/career-map-format.md`. It has one entry per job or project the user worked on. Every string is a quotation. The lines about the employer and the sentences that sum up several jobs go into `context`: see "What goes into context" below. Takes periods from the 履歴書 where the 職務経歴書 lacks them. Each line of the memo that states a piece of work goes into the entry of its job as an `action` or `result` statement. A line whose job the memo leaves open goes into `outside`. So does a line about another matter. A rebuilt map keeps the `entry_id` of every row it already had. A new row takes the next free number. As a result, the `career_entry` of each stored record keeps its row. Runs `validate_career_map.py`. Each WARN line goes into an entry, into `context` or into `outside` | |
| 0d Check | Shows the rows of the map as a list, one line each in the form `{No.}. {所属・案件}（{時期}）`, and asks in a plain message. The sentences of a row are shown in Step 1, one job at a time. Under the list come, by headline, each stored record that has no `career_entry`, and each `summary` quote of `context` that names work no row states, under the line 次の記載は、どの仕事のことか書類からは読み取れませんでした。 Each addition and correction is appended to `chronology.md`. A line of a document that the user corrected goes into `outside`, and the entry quotes the correction from `chronology`. Then the map is rebuilt and validated | 書類から読み取れた仕事は、この {n} 件です。書類に書いていない仕事（担当した案件や業務）があれば、時期とあわせて教えてください。内容が異なる部分も教えてください。なければ「なし」とお答えください。それぞれの仕事でやったことは、このあと仕事ごとに伺います。 |

No. is the number of the row: the row with the `entry_id` `c03` is 3.

After Step 0d, write the rows of the memo to `{EP}/candidates.md` as item 2 of Step 1 sets out. Every line of the memo that states a piece of work gets one row. Step 0 runs whenever the memo gains lines. The new lines get their rows here.

### What goes into context

A row of the map is a job or a project: work that the user did over a period. The lines below describe something else, and Step 0c puts each of them into `context` with its kind.

| Kind | Lines |
|---|---|
| `employer` | The name of the employer with its period. The company outline: 事業内容, 設立, 資本金, 売上高, 従業員数 and the like [ragent-company]. A line of joining, assignment, transfer, promotion or leaving |
| `summary` | A sentence of 職務要約, 自己PR or 活かせる経験・知識・技術 that sums up several jobs |

- A sentence of 職務要約 or 自己PR that states work of one job goes into that entry as a statement.
- A heading that names an employer is no row. The jobs and projects under it are the rows.
- A document that names an employer and a period and no job under it gets one row, with the line of the 職務内容 or the department as its label.

```bash
python {SKILL_DIR}/scripts/docx_text.py {file}.docx --out {CAREER}/sources/{resume | cv}.md
python {SKILL_DIR}/scripts/validate_career_map.py {CAREER}/map.json --source {CAREER}/sources/{name}.md [--source {CAREER}/sources/{name}.md ...]
```

Pass `--source` for each of `resume.md`, `cv.md`, `chronology.md` and `memo.md` that exists. The dated earlier versions are left out. The script reports an ERROR for a `--source` file that `sources` of the map does not list. Therefore a map rebuilt after Step 0d lists `chronology`. A map also lists `memo` once `memo.md` exists.

| Result of `validate_career_map.py` | Action |
|---|---|
| ERROR | Correct the map and run the script again. A quote the source lacks is rewritten word for word from the source |
| WARN on a quote that opens with an item of the company outline | Move the quote from the entry to `context` with the kind `employer`, and run the script again |
| WARN on a line of a source | Place the line by its content. Put it into an entry as a quote. When it describes the employer or sums up several jobs, put it into `context`. When the line holds contact details, education, licences, 志望動機 or 本人希望, put its number into `outside`. Do the same for a line of the memo that Step 0c puts there. A line of a document may have been corrected by the user in Step 0d. Put its number into `outside` and quote the correction from `chronology` in the entry. Then run the script again |
| WARN on an entry with `period` `null` | Go on. Step 4 asks for the period |
| PASS | Go on |

## Step 1 Inventory

The inventory lists what the user did in one job: the pieces of work, one line each. A line is a candidate for an episode. Step 1 takes one row of the map at a time, in one message, and the list grows whenever the user names more work.

1. **The row.** Take the row the request names. Otherwise take the rows that the status script marks 洗い出し前, from the latest period to the earliest. The user may stop after any row (`references/episode-interview-rules.md`).
2. **The lines of the documents and the memo.** Write one row to `{EP}/candidates.md` for each piece of work stated by the `action` and `result` statements of the map row before the question. Follow `references/episode-format.md`. The quote goes unchanged into the column やったこと. The name of its document goes into the column 出典 and the `entry_id` into the column 経歴. Statements that state the same piece of work make one row together. The earlier sentence is its line. A sentence that the file already holds is left as it is.
   - Each line of the memo that states a piece of work of this job makes one row. The row has メモ in the column 出典. The row counts among the user's own lines.
   - A line of the memo and a sentence of a document may state the same piece of work. The row then takes the line of the memo. Work that a row of the file already holds does not get a second row.
   - A line of the memo whose job the memo leaves open makes a row with `-` in the column 経歴.
   - The rows of the memo are also written at the end of Step 0, for every job at once. A new line of the memo therefore gets its row even when its job is already inventoried.
3. **The question.** One plain message for the row:

   ```text
   「{所属・案件}」（{時期}）でご自身がやったことを洗い出します。書類の記載は概要なので、書かれていないことも伺います。

   書類にあるのは次の {n} 件です。
   ・{quote}（{No.}）
   ・{quote}（{No.}）

   このほかに、この仕事でやったことを思いつくだけ 1 行ずつ挙げてください。補助的な作業や小さな工夫でも構いません。数に上限はありません。
   ・担当した業務（いつ、誰に対して、何を、どのように）
   ・挙げた成果と、工夫したこと
   ・起きたトラブルや失敗と、その対応
   書類の記載が実際と異なる場合は、番号と異なる点を教えてください。手帳や予定表、メールの履歴を見ながら進めていただいても大丈夫です。
   ```

   `{No.}` is the candidate id. A row with `period` `null` leaves the brackets and the period out. When the list holds a line of the memo, 書類にあるのは reads 書類とメモにあるのは, and 書類の記載が reads 書類やメモの記載が. For a row without such a statement or line, the three lines of the list give way to: 書類には、この仕事でやったことの記載がありません。
4. **The lines of the user.** Write each line of the reply to `candidates.md` as one row: the `entry_id` in the column 経歴, 本人 in the column 出典 and the line in the column やったこと, unchanged. A line stays one row even when it names two pieces of work. A reply of なし adds no row.
5. **A corrected sentence.** The user may say that a sentence of a document or a line of the memo differs from the fact. Then append the correction to `chronology.md` and take it into the map as Step 0d does. The row of the sentence takes 見送り in the column エピソード. The correction is a new row with 経歴の箇条書き in the column 出典.
6. **A recall aid.** When the reply names no work and gives no なし, send one recall aid and then the question again [jobcard, ragent-tanaoroshi]: 「その時期の 1 日の仕事の流れを、順に教えてください。」 Each piece of work that the reply names is one row.
7. **What follows.** After the rows are written, go on to Step 2 with the candidates of this row, without a question. When the row has no candidate without a record, go on as item 2 of Step 6 does. A user who asks for the inventory of the next job first gets it.
8. A request that already names a piece of work or an event (「障害対応の自動化の件を整理したい」) skips the question of item 3. The work in the user's words is the one new candidate, with 本人 in the column 出典, and Step 2 asks for its map row.
9. A request that names a theme and no event (「失敗談を整理したい」) gets the lead question of that theme in place of the question of item 3, with the rows of the map above it as a list:

   | Theme | Lead question |
   |---|---|
   | `success` | この一覧の仕事の中から、最も成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `failure` | この一覧の仕事の中から、失敗から最も多くを学んだ出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `hardest` | この一覧の仕事の中から、最も難しかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `other` | この一覧の仕事の中から、{the user's theme} の仕事で最も成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |

   The number at the head of the line goes into the column 経歴 as the `entry_id` of that row. A line without a number gets `-`.
10. The second set of cues goes out when the user asks for more candidates:

    ```text
    次の切り口で思い当たる出来事があれば、同じ形式で挙げてください。なければ「なし」とお答えください。
    1. 仕事の進め方や仕組みの課題に自ら気づき、改善した出来事
    2. 予期せぬトラブルや事態に対応した出来事
    3. 上司や関係部署を説得し、納得を得た出来事
    4. 顧客や社外の相手と利害を調整した出来事
    5. メンバーや後輩を育てた出来事
    ```

11. A piece of work that the user names in a later answer of either episode interview, and that no row of `candidates.md` holds, is appended as a new row with 本人 in the column 出典. No question goes with it.

The sources behind the step:

- The inventory is the キャリアの棚卸し of one job. Its guides tell the person to write out first everything they have done, as it comes to mind: the work in their charge, the customers, the results and the things they devised [ragent-tanaoroshi]. Each 業務 is written out in detail on the base of 5W1H, and the work done in a supporting part is not left out [bi-tanaoroshi]. The cues of the question follow these lists.
- The lines of the documents come first, and the question asks for the rest. The 職務経歴書 is a selection from the 棚卸し [bi-tanaoroshi, ragent-tanaoroshi], so the sentences of a row are the start of its inventory. Each is quoted word for word, since a shown value that is false is often left uncorrected [eggs-2015], and the question asks which of them differ from the fact.
- The inventory comes after the map. The Life Story Interview takes the chapters of a life first and then the key scenes that stand out in them [lsi]. A chronology supplies recall cues that an abstract question lacks: events of the same period and the order of employers [belli-cal]. A calendar gave higher quality reports than a question list in 12 of 23 comparisons [psid-ehc], and most calendar instruments increase the completeness of the accounts [glasner-2009]. The MHLW Job Card guide goes from a chart to 3 episodes and then to the 職務経歴シート [jobcard].
- A candidate is what the user did, in one line, with the row of its job. In a diary study of two adults over twenty years, the content of an event was the strongest first cue, and its date was the most effective second cue [catal-2004].
- The recall aid asks for the work of one day. The guides tell a person whose work changed little to write out one day of work in detail [ragent-tanaoroshi], and the Job Card guide gives the same aid [jobcard].
- The lead questions name the themes that mid-career interviews in Japan ask for. They are the 成功談 and the 失敗談 [mynavi], and the work the candidate is proud of, the largest failure and the hardest work, each with its own intent [mynavi-48]. Published rating scales rate the difficulty an action met [opm, tldv]. One specific example is what recruiters ask for [amazon-tips, ku], and concrete cues help the recall of one event [memory]. Priming for the best case raised the consistency of answers to behaviour questions [bdi-priming]. The lead questions therefore ask for the top case and one event, with cues and time.
- The second set of cues follows the portable skills that the MHLW publishes for the job changes of mid-career white-collar workers: 課題の設定, 状況への対応, 社内対応 and 上司対応, 社外対応 and 部下マネジメント [portable]. It is another route to the same memory, since a different cue recalls a different part of a complex event [ci-meta].
- The list takes any order and grows later. Guides to the キャリアの棚卸し tell the person to write down what comes to mind first and to add what is missing afterwards [rds-tanaoroshi], and to look at a 手帳, a schedule and mail while doing so [ragent-tanaoroshi].
- The list asks for as many lines as come to mind. A candidate brings several episodes to one interview [kaonavi, amazon-lp], and recruiters ask for a variety of examples in place of one example for every question [amazon-examples].
- The cues name failures beside results. A report of a mid-career interview holds the question of a past failure and how the candidate recovered from it [onecareer-amazon], and the failure the person learned from is one of the themes above [mynavi-48].
- A row that the user skips stays as it is, and no message presses for a line. A person asked to fill a gap may stretch the neighbouring episodes to cover it [glasner-2009].

## Step 2 Choice

1. **The candidate.** A request that names candidates by their content or by their numbers (「障害対応の自動化の件を整理して」「k03 と k07 を整理して」) takes them in that order. Otherwise the procedure takes the candidates without a record of the map row that Step 1 took last in this conversation. They come in the order of the file. Then it takes the other candidates without a record in the same order. When Step 1 has not run in this conversation, the order of the file decides alone. The user is not asked about the order. One line above the message of Step 3 says which candidate comes first. It goes out when the procedure chose the order: 「洗い出した順に、「{出来事}」から伺います。別の出来事を先に整理したい場合は、その内容を教えてください。」 The user can name another candidate in any later message. That one comes next. When the user says to drop a candidate, its row stays with 見送り in the column エピソード. The procedure never takes it again.
2. **The map row.** A candidate with `-` in the column 経歴 gets one AskUserQuestion. Its options are up to 3 map rows and 一覧にない仕事. Each row is shown by its label and its period. The answer goes into the column 経歴. 一覧にない仕事 keeps `-`, and the record then has `career_entry` `null`. Question: 「{出来事}」は、一覧のどの仕事の出来事ですか？
3. **A candidate that names a whole job.** When the line of the candidate is the label of its map row, or the user says that the line covers the whole job, run Step 1 for that row in place of Step 3. The candidate takes 見送り, and the lines of the inventory are the candidates.
4. **The theme.** No question asks for it. The theme is `work` for a candidate of the inventory. A theme that the request or the lead question of Step 1 states is taken as given: `success`, `failure`, `hardest`, or `other` with its wording stored in the answers file. With a criterion of a posting the theme is `requirement`.
5. Take the next free episode id. Write the candidate's line to `{EP}/{episode id}.answers.md` as its first paragraph. For a candidate with a document or メモ in the column 出典, the paragraph is the quotation line `> {書類名}: {quote}`. The line is the headline of the record.

## Step 3 Account

The user gets one plain message that requests the whole event. It contains the briefing. The one line of Step 2 or Step 6 stands above it:

```text
「{出来事}」を面接で話せる形に整理します。どんな状況で、何が課題で、ご自身が何をして、結果どうなったのかを、最初から最後まで順を追って教えてください。話し言葉や箇条書き、音声入力でも構いません。ご自身の行動は主語を「私は」にして書いてください。なお、覚えていない点は「覚えていない」、あとで答えたい場合は「あとで」、途中でやめるときは「中断」と入力してください。
```

`{出来事}` is the candidate's line. The account is appended to the answers file as the user wrote it, and no question interrupts it. The account is about the one piece of work that the line names.

- The account comes whole. The cognitive interview takes a free account before its questions [ci-review, ci-meta], and the Behavioral Event Interview opens with the person's own outline of the event [bei]. The guidance for interviews of witnesses in England and Wales starts with a free narrative, forbids interrupting it, and then probes each topic that the account has not covered [abe].
- The briefing gives 「私は」 as the form to speak in and allows 覚えていない. The interview script of the Behavioral Event Interview gives the same instruction to the person interviewed [bei]. An instruction to report without guessing is a component of the cognitive interview [ci-meta]. The reasons for the purpose in the first sentence, for the voice input and for the three answers are in `references/episode-interview-rules.md`.

## Step 4 Open fields

Map the account to the fields of the frame, in the order of the table. Then record what the documents and the memo state ("Values from the documents" below). After that, ask for the fields that are still open. Each field holds a part of this one piece of work:

| Field | Holds | Single question |
|---|---|---|
| `period`, `situation` | When this piece of work happened. The setting the user was in: the job it belonged to and the team with its size | Both open: その出来事があった時期と、当時のチーム体制を教えてください。 `period` alone: その出来事があった時期を教えてください。 `situation` alone: その出来事があった当時のチーム体制を教えてください。 |
| `role` | The user's own position and responsibility in this piece of work | その中で、ご自身の担当領域と責任の範囲はどこまででしたか。 |
| `task` | The problem this piece of work had to solve. The goal the user had to reach, with its deadline and its target figure | この出来事では、何が課題で、ご自身は何を達成する必要がありましたか。期限や目標の数値があれば、あわせて教えてください。 |
| `actions[].did` | The steps the user took on that problem and toward that goal, in the order of events | そのときご自身が実際に取った行動を、起きた順に 3〜5 個挙げてください。 |
| `result` | What changed through those actions, set against the goal | その行動の結果、状況はどう変わりましたか。数値で表せる成果があれば、具体的な数字も教えてください。 |

1. A field is open when the account lacks a sentence for it about this piece of work and no sentence of "Values from the documents" states it. A sentence about the whole job is context. Such a sentence may give the purpose or the scale of the project. It may list the user's duties in it or state the result of the project as a whole. One such sentence may open `situation` ahead of the period and the team of this piece of work. It fills no field on its own. It never fills `task`, `actions` or `result`. The exception is the period quotation in the map row of the candidate. That quotation fills `period`. The open fields of one row of the table get one question. A filled field gets none.
2. `actions` takes one element for each action of the user that the account states, in the order of events. The `did` of an element is that action in the user's words. The question on `actions` goes out only when neither the account nor the candidate's own sentence states an action of the user.
3. The account may tell a second piece of work with a goal or a result of its own. The record then keeps the piece that the line of the candidate states. Each other piece is appended to `candidates.md` as a new row in the user's words. The row has 本人 in the column 出典. Step 5 gives the count of the new rows. An action that serves another goal goes the same way.
4. Before the first question, say how many follow: 「あと {n} 点だけ伺います。」 With no open field, go to Step 5.
5. The question on `situation` and the question on `role` open with a cue line when the map holds a sentence for the field. See "Cue lines" below.
6. The open fields go out in the block form. They are numbered lines with three to a message at most. The user can ask for the single form at any time. In that form each question is one message (`references/episode-interview-rules.md`).
7. An answer of 覚えていない sets the field to `null` and adds it to `not_recalled`. An answer of あとで leaves the field `null` and outside `not_recalled`. Each field is asked once. A second answer that still lacks content for the field leaves it open.
8. A sentence of the account that states a reason, a difficulty, a lesson or what other people said fills its field of the record as well. Those fields are `reason`, `basis`, `obstacle` and `detail` of an action, `success_measure`, `constraints`, `lesson` and the angles. The deep dive then skips the question.

### Values from the documents

A value that the documents or the memo state is recorded without a question. The account has priority. A field that the account fills keeps the user's account.

| Field | The sentence it takes |
|---|---|
| `period` | The `period` quote in the map row of the candidate |
| `task`, `actions[].did`, `result` | The candidate's own sentence for the parts that this sentence states. It is the one sentence of a document or the one line of the memo that seeded the row of the candidate |

- Append the quotation line `> {書類名}: {quote}` to the answers file first, and fill the field from it afterwards. The candidate's own sentence is already the first paragraph of that file (Step 2) and is appended once only.
- `{書類名}` is 履歴書 for the source `resume`, 職務経歴書 for `cv`, 経歴の箇条書き for `chronology` and メモ for `memo`.
- `period`, `task` and `result` filled in this way are listed in `from_document`. An action filled in this way is one element of `actions`. Its `did` is the part of the sentence that states the action.
- `actions` takes the candidate's own sentence alone. The other `action` and `result` statements of the row belong to other candidates.
- A candidate with 本人 in the column 出典 has no sentence of its own. An event outside the map has no period quotation. Their fields are filled from the account and the questions.
- Step 5 shows each value with its mark, and the user corrects it there.

### Cue lines

A cue line quotes one sentence of the user's documents before the question on `situation` or `role`. The sentences of the row describe the whole job. The cue therefore opens with この仕事について. The question after it asks about this piece of work. The question keeps its wording and always goes out. An event outside the map has no row, and its questions go out without a cue.

| Question | Cue | Wording of the cue line |
|---|---|---|
| `situation` | The first statement with the `field` `situation` in the map row of the candidate | この仕事について、{書類名}には「{quote}」と記載されています。 |
| `role` | The first statement of the row with the `field` `role` | この仕事について、{書類名}には「{quote}」と記載されています。 |

- When the reply says that the quoted sentence holds for this piece of work as it stands, the sentence, or its confirmed part, is appended to the answers file as a quotation line `> {書類名}: {quote}`, before the reply. The field takes the sentence and is listed in `from_document`. A reply in the user's own words fills the field from the reply.
- In the block form, the cue precedes its question on the same numbered line.

The sources behind the step:

- The frame follows the fields that the published guides give: the context and the user's own part [ci-meta, opm, amazon-guide], the action in the first person [bei, opm, kaonavi] and the result with figures [amazon-tips, opm, tldv]. Candidates' own stories run thin on action and result [storytelling]. The questions on `actions` and `result` therefore stay in the frame.
- The questions follow the lists that guides for interviewers print for each part of STAR. For the situation they ask for the team the person worked in [rds-star]. For the task they ask for the problem the person saw and for the goal that was set [kaonavi], and for the problems and barriers on the way to the goal [rds-star]. The question on `task` therefore asks for the problem and the goal together, and the request for the account names the problem.
- Reports of mid-career interviews show the order of the fields. One candidate was asked what the work was, then the candidate's own role in it, then the hardest point of it [note-sier]. Another report holds the question of how the candidate found a customer's problem and led it to a solution [onecareer-accenture]. Interviewers tell candidates to keep the situation and the role short and to give the action in full [issoh-star].
- Each field belongs to one piece of work. The guides to the 棚卸し have the person write out, for one episode, the mission and the situation at the time, the problem, the action taken and the result [ragent-tanaoroshi], and recruiters ask for one specific example [amazon-tips, ku].
- A 職務経歴書 has no fixed form. The キャリア式 has no single chronology [mynavi-career, mynavi-chrono]. Step 0c therefore takes periods from the 履歴書 where the 職務経歴書 lacks them. Step 4 asks for a period that the documents and the memo leave out.
- The map and the cue lines hold verbatim quotations alone. A shown value draws false confirmation. Of 393 respondents, 69.9% left a false preload uncorrected. This happened more often with complex histories [eggs-2015]. The question therefore goes out after every cue. A value recorded without a question is marked in Step 5 beside the request for corrections. A script compares each quote with its source.
- A cue names its source, and a field with no sentence keeps its open question, as reactive dependent interviewing does [jssam-2019, field-methods-2013].
- The cue line is quoted word for word, since supplied details and confirmatory feedback raise false reports [confab-2023, implant-2023]. The recall aid and the cue table keep the answer the user's own.
- LLM extraction fails mostly by leaving entries out and by merging two roles [npj-llm, resumebench]. A second LLM pass detects omissions at chance level, and a check that lists the source's facts and verifies each one recovers detection [omission]. `validate_career_map.py` therefore reports every figure and name of a document that the map leaves out, and Step 0d asks which work the map lacks.

## Step 5 Record

1. Write `{EP}/{episode id}.json` with the Write tool, by `references/episode-format.md`, as schema 1.3:
   - Each string takes its figures, Latin and katakana words and names from the answers file in the user's form.
   - `headline` is the candidate's line. The label of a map row is never a headline.
   - `theme` is the one Step 2 gives.
   - `situation`, `role`, `task` and `result` each hold what the user said about this piece of work. Sentences of several documents are never joined into one field.
   - `career_entry` is the `entry_id` of the candidate's map row, or `null` for an event outside the map.
   - `from_document` lists the nullable fields recorded from a sentence of a document or of the memo.
   - Every action holds `detail`, `reason`, `basis` and `obstacle`, each `null` unless item 8 of Step 4 filled it.
   - `angles` holds an element for each angle that item 8 of Step 4 filled, and is empty otherwise.
   - `deep_dive` is `null`.
2. Validate, with one `--source` for every `.md` file under `{CAREER}/sources/`, the dated earlier versions included:

   ```bash
   python {SKILL_DIR}/scripts/validate_episode.py {EP}/{episode id}.json --answers {EP}/{episode id}.answers.md --source {CAREER}/sources/{name}.md [--source {CAREER}/sources/{name}.md ...]
   ```

   | Result | Action |
   |---|---|
   | ERROR on a field rule | Correct the record and run the script again |
   | ERROR on a quotation absent from every source | Rewrite the quotation line word for word from the source file and run the script again. When the quotation comes from an earlier version, check that the dated file is passed |
   | ERROR on an item absent from the answers | Rewrite the string in the user's form and run the script again. When the record needs an item the answers lack, ask the user for it in a plain message. The formal name behind an abbreviation is an example. Append the answer to the answers file and run the script again |
   | WARN on a `null` field of the frame | The user answered あとで, or the field was never asked. Ask its single question when it was never asked. A field answered あとで stays open, and the reply lists it |
   | PASS | Go on |

3. Show the record under the four STAR labels. The mark （書類の記載から記録） follows each field in `from_document` and each action taken from a quotation line. For a quotation line of the memo the mark is （メモの記載から記録）. Under the record ask once: 「修正が必要な点だけ教えてください。なければ「なし」とお答えください。」 A correction is appended to the answers file before the record changes. A corrected field leaves `from_document`. Then the script runs again. The script compares the record with the whole answers file. A value the user has corrected therefore still passes it. After a correction, show the changed fields again in the corrected wording. Item 3 of Step 4 may have added rows to `candidates.md`. In that case one line under the record gives their count: 「ほかに伺ったやったこと {n} 件を、別の候補として一覧に追加しました。」
4. Ask for the confidential items: 「ここまでの内容に、社外へ出せない企業名や金額、未公表の情報は含まれていますか。ある場合は、該当する言葉と伏せる際の言い換え表現を教えてください。なければ「なし」とお答えください。」 Each item goes into `confidential` with its `say_instead` wording. In the block form, items 3 and 4 are the two numbered lines of one message.
5. Write the episode id into the column エピソード of the candidate's row in `candidates.md`.

Acceptance alone cannot separate a correct value from approval without reading [unedited]. Step 5 therefore marks each value that comes from a document or the memo. Recruiters warn against disclosing confidential matters of an employer [amazon-mistakes, crex].

## Step 6 Next

1. Run the status script again and read the candidates without a record and the jobs marked 洗い出し前.
2. Go on without a question. One line says what comes next and how to stop. The message of that step follows it in the same reply:

   | State | What follows | The line |
   |---|---|---|
   | A candidate without a record remains | Steps 2 and 3 for the next candidate, in the order of Step 2 | 記録を保存しました。続けて「{次の出来事}」を伺います。「中断」と入力すると、ここで止められます。 |
   | No candidate is left, and a job marked 洗い出し前 remains | Step 1 for that job | 整理していない候補はありません。続けて「{所属・案件}」でやったことを伺います。「中断」と入力すると、ここで止められます。 |
   | No candidate is left, and every job has its inventory | The closing reply of item 3 | 整理していない候補はありません。「{出来事}の件を深掘りして」と送ると、面接官が重ねて尋ねる質問の準備に進めます。 |

   A job whose question of Step 1 went out in this session counts as inventoried here. This holds even when the reply was なし and the script still marks it 洗い出し前. The line starts with 続けて after an inventory that did not write any record. In the last row it stays as it is. The user changes what follows by saying so. A request to deepen the episode just recorded runs `references/procedure-episode-deep-dive.md` for it. A request for more candidates sends the second set of cues of Step 1.
3. The reply that closes the procedure at the end or on 中断 gives three lines at most and one path:
   - the headline of the episode recorded last, with the labels of its fields left open with あとで
   - the count of the candidates without a record and of the jobs marked 洗い出し前
   - one request that continues the work, with the content of an episode or of a company in it. Examples are 「{出来事}の件を深掘りして」 or 「{会社名} の面接に向けてエピソードを合わせて」. The request can start a new session. The line of that row takes this place in the last state of item 2
   - the path of the record

   Show the table of the status script and the `not_recalled` fields when the user asks for them. The same holds for the result of `validate_episode.py`.

## An episode for one criterion

Part 2 of `references/procedure-episodes.md` sends a criterion of a posting that no stored episode shows. The steps then run with these changes:

1. Step 1 shows the candidates without a record in one AskUserQuestion, up to 3, with the question 評価基準「{criterion}」に最も近い出来事はどれですか？ The candidates whose line names the work or the conduct of the criterion come first. Other takes an event the list lacks.
2. With no candidate without a record, the lead question goes out in a plain message: 「応募先の評価基準「{criterion}」に最も近い仕事の中から、一番成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。」
3. The theme is `requirement`.
4. Step 6 returns to Part 2 in place of the next candidate.

## A record of a whole job

The status script marks two kinds of record with 仕事全体をまとめた記録: a record whose headline is the label of its map row, and a record in which two or more actions are sentences of the documents of that row. Such a record sums up a job, and its fields mix several pieces of work. The section also applies when the user says that a record mixes several pieces of work. The record is turned into the record of one piece of work:

1. Run Step 1 for the map row. Before the question of Step 1, write each `did` of the record to `candidates.md` as a row with 本人 in the column 出典, unless a row already holds that work.
2. A record can lack an action in the user's words. It then has no action at all, or every `did` of it is a sentence of a document. Step 1 has already written those sentences as rows. One AskUserQuestion: 「{headline}」の記録には、ご自身の言葉で書かれた行動がありません。記録と回答のファイルを削除して、洗い出したやったことから整理し直しますか？ Options: 削除する／残す. On 削除する, delete the record and its answers file. Then empty the column エピソード of each row of `candidates.md` that holds its id. On 残す, leave both as they are.
3. For any other record, one AskUserQuestion offers up to 3 of the rows of item 1 and ほかの候補を表示する while more remain. Question: 「{headline}」の記録は、仕事全体をまとめたものです。どのやったことの記録として残しますか？
4. Rewrite the record for the chosen row, as schema 1.3 by `references/episode-format.md`:
   - `headline` is the line of the row, and the line is appended to the answers file.
   - `actions` keeps the actions that serve this piece of work. The other actions stay in `candidates.md` as candidates.
   - `situation`, `role`, `task` and `result` keep what the answers file states about this piece of work. A value about the whole job gives way to `null`, and its name leaves `from_document`. `period` can keep the period quotation of the map row.
   - A layer of an action that the record lacks is `null`. `deep_dive` is `null` when the record lacks it, and `confidential` is `[]` when it is `null`. A key of `not_recalled` outside the keys of `references/episode-format.md` is dropped, and its question is open again.
5. Go on at Step 4 with the fields now open, and write the episode id into the row of `candidates.md` in Step 5.

## Resuming

An answers file with no record beside it is an episode in progress. Read the answers file and `candidates.md`. The first paragraph is the candidate's line. When the file holds no account, send the message of Step 3. Otherwise map the paragraphs to the fields as Step 4 does and go on at the first open field. A paragraph that fits several fields, such as a lone 覚えていない, leaves all of them open, and those fields are asked again. The theme is `work` when no stored answer states another.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path career` and `--path episodes` print the two directories |
| `scripts/docx_text.py` | `{file.docx} --out {text file}`. Writes one line per paragraph or table row. Exit 0 success, 1 for a file that is no Word document |
| `scripts/validate_career_map.py` | `{map.json} --source {file} [--source {file} ...] [--json]`. Checks every quote against its source, lists the lines the map leaves out and reports a line of the company outline that sits in a row. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--source {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL. The checks are listed in `references/episode-format.md` |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stage of every episode and the episodes in progress. Lists the candidates without a record and the count for each theme. For each map row it lists the count of やったこと, the mark 洗い出し前 and the records. Each record has its headline beside the id. It marks a record that sums up a whole job. Exit 0 listed, 2 unreadable directory |

## References

| File | Holds | Read at |
|---|---|---|
| `references/episode-interview-rules.md` | The rules both episode interviews share | Before the first question |
| `references/career-map-format.md` | The career map and the checks of `validate_career_map.py` | Step 0 |
| `references/episode-format.md` | The record, the answers file, the candidates file and the checks of `validate_episode.py` | Steps 1, 2 and 5 |
| `references/procedure-episode-deep-dive.md` | The deep dive on a stored record | Step 6 |
| `references/procedure-episodes.md` | The criteria of one posting, which send a criterion here | An episode for one criterion |
| `references/pii-boundary.md` | That `career/` and `episodes/` stay in the main session | Every step |
| `references/question-protocol.md` | One question per AskUserQuestion call, and free text in plain messages | Every step |

## Sources

The rows from amazon-guide to opm were read on 2026-12-08 and 2026-12-10. The rows from eggs-2015 to resumebench were read on 2026-12-12. The rows from cdm to andreadis-2020 were read on 2026-12-13. The rows from bi-tanaoroshi to onecareer-amazon were read on 2026-12-14. Of the two onecareer pages, the part shown without a login was read. A date is the one the page or the paper states.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| amazon-guide | Amazon (About Amazon) | Amazon interview process: A step-by-step guide | 2025-04-08 | https://www.aboutamazon.com/news/workplace/amazon-interview-guide |
| amazon-lp | Amazon (About Amazon) | How to use Amazon's Leadership Principles in your interview | 2025-05-14 | https://www.aboutamazon.com/news/workplace/amazon-leadership-principles-interview |
| amazon-tips | Amazon (About Amazon) | 11 Amazon interview tips from recruiters and hiring managers | 2024-02-06 | https://www.aboutamazon.com/news/workplace/recruiters-offer-their-best-tips-for-interviewing-at-amazon |
| amazon-mistakes | Amazon (About Amazon) | 6 things you should never do in an Amazon job interview | 2024-10-07 | https://www.aboutamazon.com/news/workplace/amazon-job-interview-mistakes |
| bei | Public Impact / Opportunity Culture | Behavioral Event Interview Script and Notetaker Script | 2026 | https://docs.google.com/document/d/1IU6LooLR_QYt69bEu5RCDI13nvTYlYxwsuVBzCiAbjs/export?format=pdf |
| ku | University of Kansas Human Resources | Behavioral Interview Questions | 2024 | https://humanresources.ku.edu/behavioral-interview-questions |
| ci-review | Psychology, Crime and the Law (Memon and Higham) | A review of the cognitive interview | undated copy | https://web-archive.southampton.ac.uk/cogprints.org/640/1/memon.ci_review.html |
| ci-meta | Psychology, Public Policy, and Law | The Cognitive Interview: A meta-analytic review and study space analysis of the past 25 years | 2010 | https://repository.royalholloway.ac.uk/items/2f9938b0-c01b-7310-9ec8-e0aee92c9d17/9/Memon_Meissner_et_al_2010.pdf |
| bdi-priming | Personnel Assessment and Decisions | Enhancing Consistency of Maximal Responding in Behavior Description Interviews: An Exploration of Priming and Response Length | 2024 | https://doi.org/10.25035/pad.2024.01.001 |
| memory | Consciousness and Cognition | Direct and generative autobiographical memory retrieval: How different are they? | 2019 | https://pure.au.dk/ws/files/169169234/Direct_and_generative_autobiographical_memory_retrieval_Accepted_manuscript_2019.pdf |
| tldv | tl;dv | tl;dr of Behavioral Interview Questions | undated page | https://tldv.io/blog/behavioral-interview-questions/ |
| kaonavi | カオナビ | コンピテンシー面接とは? 質問例と評価方法、手順、評価シート | 2026-08-13 | https://www.kaonavi.jp/dictionary/competency_mensetsu/ |
| storytelling | Journal of Business and Psychology | Storytelling in the Selection Interview? How Applicants Respond to Past Behavior Questions | 2014 | https://link.springer.com/article/10.1007/s10869-014-9350-0 |
| crex | CREX | 転職活動の守秘義務はどこまで?面接で話していいことの具体例 | undated page | https://crexgroup.com/ja/tenshoku/career-preparation/jjob-change-confidentiality-guide/ |
| mynavi-48 | マイナビ転職 | 転職面接で必ず聞かれる5つの質問と回答例 | 2026-07-07 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/48/ |
| mynavi | マイナビエージェント | 中途採用・転職面接の質問と回答例まとめ | 2026-01-08 | https://mynavi-agent.jp/knowhow/career_interview/ |
| opm | U.S. Office of Personnel Management | Structured Interviews: A Practical Guide | 2008-09 | https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf |
| eggs-2015 | Survey Research Methods (Eggs and Jäckle) | Dependent Interviewing and Sub-Optimal Responding | 2015 | https://ojs.ub.uni-konstanz.de/srm/article/view/5860/5602 |
| belli-cal | Statistics Sweden conference paper (Belli et al.) | Comparison of verbal behaviors between calendar and standardized conventional questionnaires | undated paper | https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/comparison-of-verbal-behaviors-between-calendar-and-standardized-conventional-questionnaires.pdf |
| jssam-2019 | Journal of Survey Statistics and Methodology | Is That Still the Same? Has That Changed? On the Accuracy of Measuring Change with Dependent Interviewing | 2019 | https://repository.essex.ac.uk/24498/1/JSSAM%20-%20dependent%20interviewing%20v3%20-%20Essex%20deposit.pdf |
| field-methods-2013 | Field Methods | Evaluating the Effect of Dependent Interviewing on the Quality of Measures of Change | 2013 | https://doi.org/10.1177/1525822x13491860 |
| psid-ehc | Panel Study of Income Dynamics, University of Michigan | Event History Calendar (PSID Technical Series Paper 2003-01) | 2003 | https://psidtest.isr.umich.edu/publications/Papers/tsp/2003-01_EHC.pdf |
| jobcard | 厚生労働省 (東京ハローワーク) | ジョブ・カードを使ってキャリア・プランをデザインしよう! | 2026 | https://jsite.mhlw.go.jp/tokyo-hellowork/content/contents/jobcardguide2_2026.pdf |
| npj-llm | npj Digital Medicine | A framework to assess clinical safety and hallucination rates of LLMs for medical text summarisation | 2025 | https://doi.org/10.1038/s41746-025-01670-7 |
| omission | arXiv | LLM Judges Verify Presence, Not Absence: Omission Blindness in AI Clinical Notes and What Recovers It | 2026 | https://arxiv.org/html/2608.31016 |
| unedited | medRxiv | The unedited acceptance rate: a review-fidelity metric for human-in-the-loop clinical AI | 2026-11 | https://doi.org/10.64898/2026.11.19.26368546 |
| mynavi-career | マイナビエージェント | 職務経歴書のキャリア式とは? | 2026-12-08 | https://mynavi-agent.jp/knowledge/prepare/1092.html |
| mynavi-chrono | マイナビエージェント | 編年体式・逆編年体式の職務経歴書 | 2026-01-08 | https://mynavi-agent.jp/knowledge/prepare/683.html |
| confab-2023 | Memory | Factors affecting the forced confabulation effect: a meta-analysis of laboratory studies | 2023 | https://doi.org/10.1080/09658211.2023.2185931 |
| implant-2023 | International Journal of Clinical and Health Psychology | Implanting rich autobiographical false memories: Meta-analysis for forensic practice and judicial judgment making | 2023 | https://doi.org/10.1016/j.ijchp.2023.100386 |
| resumebench | Association for Computational Linguistics | ResumeBench (EMNLP 2025 main, 2025.emnlp-main.1626) | 2025 | https://aclanthology.org/2025.emnlp-main.1626.pdf |
| cdm | Proceedings of the Annual Meeting of the Cognitive Science Society 28 (Sieck, McHugh & Smith) | Use of Cognitive Field Research Methods to Investigate Cultural Groups: The Case of Individual Decision Making in Middle Eastern Crowds | 2006 | https://escholarship.org/content/qt0vx9s07v/qt0vx9s07v.pdf |
| odinot-2013 | PLoS ONE 8(10) (Odinot et al.) | Are Two Interviews Better Than One? Eyewitness Memory across Repeated Cognitive Interviews | 2013-10-03 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0076305 |
| bizreach-sowa | BizReach withHR (ビズリーチ) | 【イベントレポート】基礎から学ぶ面接官養成講座　ミスマッチを防ぐための見極めと評価（第4回／全6回） | 2024-12-12 | https://media.bizreach.biz/43374/ |
| portable | 厚生労働省 | ポータブルスキル見える化ツール（職業能力診断ツール） | undated | https://www.mhlw.go.jp/stf/newpage_23112.html |
| lsi | Foley Center for the Study of Lives, Northwestern University (McAdams) | The Life Story Interview – II | 2007 | https://cpb-us-e1.wpmucdn.com/sites.northwestern.edu/dist/4/3901/files/2020/11/The-Life-Story-Interview-II-2007.pdf |
| catal-2004 | Memory & Cognition 32(2) (Catal & Fitzgerald) | Autobiographical memory in two older adults over a twenty-year retention interval | 2004 | https://link.springer.com/content/pdf/10.3758/BF03196861.pdf |
| glasner-2009 | Quality & Quantity 43 (Glasner & van der Vaart) | Applications of calendar instruments in social surveys: a review | 2009 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2798968/ |
| ragent-tanaoroshi | リクルートエージェント | キャリアの棚卸しとは？やり方やフォーマットの活用方法を解説 | 2026-08-12 | https://www.r-agent.com/guide/start/21133/ |
| rds-tanaoroshi | リクルートダイレクトスカウト | 「キャリアの棚卸し」とは？目的やメリット、具体的な方法を解説 | 2025-03-26 | https://directscout.recruit.co.jp/contents/article/29416/ |
| amazon-examples | Amazon (About Amazon) | 6 common mistakes candidates make during their Amazon job interview—and tips to avoid them | 2024-05-01 | https://www.aboutamazon.com/news/workplace/amazon-jobs-interview-mistakes |
| abe | UK Ministry of Justice | Achieving Best Evidence in Criminal Proceedings: Guidance on Interviewing Victims and Witnesses, and Guidance on Using Special Measures | 2022-01 | https://assets.publishing.service.gov.uk/media/6492e26c103ca6001303a331/achieving-best-evidence-criminal-proceedings-2023.pdf |
| andreadis-2020 | Survey Research Methods 14(1) (Andreadis & Kartsounidou) | The Impact of Splitting a Long Online Questionnaire on Data Quality | 2020 | https://ojs.ub.uni-konstanz.de/srm/article/download/7294/6872 |
| bi-tanaoroshi | Business Insider Japan | “残念な職務経歴書”から卒業。5ステップの「キャリアの棚卸し」で強みを言語化する方法 | 2020-04-27 | https://www.businessinsider.jp/article/211617/ |
| ragent-company | リクルートエージェント | 職務経歴書の「会社概要・事業内容」の書き方と例文 | 2026-08-12 | https://www.r-agent.com/guide/start/4404/ |
| mynavi-pages | マイナビエージェント | 職務経歴書の適切な枚数とは？最適な枚数にまとめるためのポイント | 2026-01-08 | https://mynavi-agent.jp/knowledge/prepare/677.html |
| rds-star | リクルートダイレクトスカウト | STAR面接とは？導入のメリットと質問例、注意点や導入のポイントを解説 | 2024-09-02 | https://directscout.recruit.co.jp/biz/guide/article/2906/ |
| issoh-star | 株式会社一創 | コンピテンシー面接とは？質問例とSTARの深掘り、評価シートの記入例 | 2026-11-17 | https://www.issoh.co.jp/md/column/9008 |
| note-sier | note (タマオ@ライフ雑記) | 【体験談】30代Sierの転職面接で聞かれたこと | 2025-08-18 | https://note.com/fine_macaw1840/n/n63a1f9325a17 |
| onecareer-accenture | ワンキャリア転職 | アクセンチュア(戦略コンサルタント)の選考体験談詳細_中途面接(1次面接)_No.32006 | 2026-11-14 | https://plus.onecareer.jp/companies/4/selection_reports/32006/interview/1 |
| onecareer-amazon | ワンキャリア転職 | アマゾンジャパン(チームマネージャー)の選考体験談詳細_中途面接(1次面接)_No.11276 | 2026-03-11 | https://plus.onecareer.jp/companies/182/selection_reports/11276/interview/1 |
