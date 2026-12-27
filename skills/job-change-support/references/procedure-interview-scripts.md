# Answer script procedure

Writes the user's answer to one interview question as a script in spoken Japanese. The material is:

- the stored files that Step 1 lists. These are the user's documents and memo about their work and the career map. They are also the files of the episodes and the earlier answers
- a memo that the user hands over with the request as bullet points, fragments or notes

The procedure drafts the answer in the form that the guides to mid-career interviews give for the question. The draft is shown first. The user is then asked for the parts that are the user's own. The answer is written as lines to say aloud, with cue lines and lines for follow-up questions. A script checks the record and the script against the user's words.

The procedure runs in the main session, on its own request (「自己紹介を台本にして」「転職理由の答えを作りたい」「このメモを面接で話せる形にして」) or from the interview preparation (`references/procedure-interview-prep.md`).

| The request brings | The procedure writes |
|---|---|
| A question and a memo | The memo file, the answer record and the script of that question |
| A question alone | The same, drafted from the stored files. Step 4 asks for what the files lack |
| A memo alone | The same, after the question is identified in Step 0 |
| The standard questions as a whole | One answer at a time, by the section "Several questions" |
| The time of a reading aloud, or the points the user confirmed | `read_aloud` of the answer record (section Reading aloud) |
| A request to see whether the answers connect (「一貫性を確かめたい」「3 つの回答がつながるか確認したい」) | The story file of the scope (section The story of three answers) |
| A request for a last check (「最終チェックをしたい」「面接準備のチェックリストを確認したい」「準備の抜けを確認したい」) | The output of the final checklist, which lists what the files lack (section The final checklist) |

## Principles

1. **The procedure adds the words of a sentence and no fact.** A period, a figure, a role, a name, a result, a reason, a feeling and a wish come from the memo, from a document the user handed over or from a stored answer of the user. The conversion adds particles, predicates, polite endings and connectives (`references/spoken-style.md`, From a memo to lines). It also adds the fixed lines of a template: the greeting and the closing of a self-introduction. `scripts/validate_script.py` compares the record and the script with the memo.
2. **The draft comes before the questions.** The user's own texts are read in full before any question on the content of the answer. What they hold for the question is drafted and shown first. A required element that the memo and the files leave empty then becomes one question to the user. So does a point that a check finds. The procedure never proposes the content of an answer. Every figure, name and detail in a question is one the user has given (`references/episode-interview-rules.md`, Conduct of the interviewer).
3. **The form comes from the guides, and the content from the user.** A template gives the order of the parts and the size of each. It also says which content goes under 追加で聞かれたら. Each rule cites its guide (`references/interview-question-templates.md`, the Build lists). A reply states what the answer holds and what it lacks. Rating the memo, the answer or the user is out. So are a comparison with another person's answer and a forecast of an employer's reaction.
4. **The STAR records are read and never rewritten.** An answer on an experience takes its content from a stored episode record in the order SITUATION, TASK, ACTION and RESULT. This procedure writes nothing under `episodes/`. A fact that the record lacks is added by the two episode procedures.
5. **The script is for saying aloud and not for memorising.** 台本 is the full text, for reading aloud and timing. 要点 is the cue lines that the user keeps (`references/spoken-style.md`, The script is not memorised).
6. **Small sittings.** One sitting asks five questions at most for one answer, states the count first and ends with stored files. The user can close any question with 話さない, あとで or 中断.
7. **The user decides what is said.** An element closed with 話さない stays out of the script and is never asked again. A warning of the validator on wording is shown, and a sentence that the user wrote stays as the user wrote it.
8. **Everything runs in the main session.** The memo, the record and the script are personal information. No agent receives them (`references/pii-boundary.md`).
9. **The user judges what the user alone can judge.** After a reading aloud, the user says which self-checks hold. For the story, the user says whether one answer leads to the next. The procedure records these answers as given and confirms none of them in the user's place.
10. **A reply fits a phone screen.** It holds the lines of 台本, three lines at most on the length and the gaps, and one path. It ends with one block of three questions at most or with one request. The request to read the script aloud is such a request. The material for the reverse questions is a list that the user picks from. It stands outside the limit. The files keep the tables, the cue lines, the follow-up lines and the results of the checks. The user can ask for any of them.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/interview/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/interview/{scope}/{question id}.memo.md` | What the user wants to say, as the user wrote it, with each later answer and correction appended | main session |
| `career-private/interview/{scope}/{question id}.json` | The answer record: the points of the memo sorted into the elements of the template | main session |
| `career-private/interview/{scope}/{question id}.md` | The script: 台本, 要点 and 追加で聞かれたら | main session |
| `career-private/interview/{scope}/story.json` | The story file of the scope: the answers that tell the story of the job change and the state of each link between them | main session |
| `career-private/talks/{posting id}/mock/` | The mock interviews of one posting | counted here for the final checklist |
| `career-private/episodes/{episode id}.json`, `.answers.md` | The STAR record of an episode and the user's answers behind it | read here |
| `career-private/episodes/candidates.md` | The inventory of the user's work, one row for each piece of work | read here |
| `career-private/career/map.json`, `career-private/career/sources/` | The career map and the user's documents. `sources/memo.md` is the user's memo about their work | read here |
| `career-private/talks/{posting id}/questions.md` | The question table of one posting | read here for a `Q` id |
| `companies/{company slug}/postings/{posting id}/posting-check.json` | The posting | read here for an answer for one posting |
| `companies/{company slug}/research/{YYYYMMDD}/report.ja.md` | The research report of the company | read here for an answer for one posting |

`{scope}` is `common` or a posting id, and `{question id}` is an `S`, a `Q` or an `X` id. `references/interview-script-format.md` is the specification of the three files and of the story file.

In the commands below, `{IV}` = `{DATA_ROOT}/career-private/interview`, `{EP}` = `{DATA_ROOT}/career-private/episodes`, `{CAREER}` = `{DATA_ROOT}/career-private/career` and `{TALKS}` = `{DATA_ROOT}/career-private/talks`. Create `{IV}/{scope}/` on the first write.

## From the material to a script

| Stage | What happens | Where the rule is |
|---|---|---|
| Gather | The memo is stored as given. The stored files are read in full. The sentences that the template selects are added to the memo as quotations | `references/interview-question-templates.md`, the Build lists |
| Sort | Each point of the memo goes to one element of the template, in the user's wording | `references/interview-question-templates.md`, Templates |
| Find | The required elements without a point, and the points that a check finds, are listed | `references/interview-question-templates.md`, Templates and Checks |
| Write | The points become spoken sentences in the order and the size of the template. What exceeds them moves to 追加で聞かれたら | `references/interview-question-templates.md`, the Build lists, and `references/spoken-style.md` |
| Check | The record and the script are compared with the memo, the wording table and the length | `references/interview-script-format.md`, Validation |
| Ask | Each item of the list is one question with fixed wording, asked under the draft. The answer is appended to the memo | Step 4 |

## Steps

| Step | What the main session does | Fixed wording |
|---|---|---|
| 0 Question | Identifies the question, the scope and the length | See "Step 0" |
| 1 Material | Stores the memo unchanged and gathers the material of the stored files | |
| 2 Sort | Sorts the points into the elements | |
| 3 Find | Lists what the answer lacks | The tables of the catalog |
| 4 Ask | Asks five questions at most, under the draft where one exists | The questions of the catalog |
| 5 Record | Writes and validates the record | |
| 6 Script | Writes and validates the script | |
| 7 Reply | Shows the draft and the first questions, and takes corrections | See "Step 7" |

The place of Step 4 depends on the record.

| The record | Order of the steps |
|---|---|
| A required element holds a point | 0, 1, 2, 3, 5, 6, 7. The draft is written with what exists, and Step 7 asks the questions of Step 4 under it |
| No required element holds a point | 0, 1, 2, 3, 4, 5, 6, 7. There is nothing to draft, so the questions come first |

### Step 0 Question

1. Read `references/interview-question-templates.md`, `references/spoken-style.md`, `references/interview-script-format.md` and `references/episode-interview-rules.md`.
2. Run the status script:

   ```bash
   python {SKILL_DIR}/scripts/interview_status.py {IV}
   ```

3. Identify the question.

   | The request | The question |
   |---|---|
   | Names a question that matches `Question` or `Other wordings` of a catalog row | That row, with its `S` id and its template |
   | Names a row of `talks/{posting id}/questions.md` | That row, with its `Q` id. The template is the one of the catalog question nearest to it (`references/interview-question-templates.md`, The questions of the question table), or `point` |
   | Names a question that matches no row | A question of the user's own: the next free `X` id of the folder, in the user's wording, with the template `point` or the one whose elements fit the question |
   | Hands over a memo and names no question | One AskUserQuestion offers up to three questions that the memo fits. Question: このメモは、どの質問への回答として作りますか？ |
   | Asks for the standard questions as a whole | The section "Several questions" |

   A question with stored files continues from them: read the memo and the record, and go to the step that the state calls for.
4. A question on a matter of `references/interview-question-templates.md`, Questions the catalog leaves out, gets no script. Say so with the reason and the two sources of that section.
5. Decide the scope.

   | The question | The scope |
   |---|---|
   | `Scope` is `common` | `common`. When the request names a posting, the posting id |
   | `Scope` is `posting`, or the id is a `Q` id | The posting id of the request. When the request names none and posting checks are stored, one AskUserQuestion offers up to three of them. Question: どの応募先に向けた回答を作りますか？ |
   | `Scope` is `posting` and no posting check is stored | One AskUserQuestion. Question: 応募先の求人票がまだ保存されていません。どのように進めますか？ Options: 求人票を確認してから作る／応募先を決めずに下書きを作る. The first hands over to the posting check (`references/procedure-posting-check.md`). The second writes under `common`, and the reply of Step 7 says that the answer names no posting yet |

6. Decide the length. It is the `Length` of the template. A length that the user states (「30 秒で」「2 分で話したい」) replaces it, within 10 to 300 seconds. A second length of the same answer is a question of the user's own with the same template: 「自己紹介（3 分）」.

### Step 1 Material

The step does not ask the user for a memo. It stores what came with the request and gathers the rest from the stored files.

1. Append a memo that came with the request to `{IV}/{scope}/{question id}.memo.md` with the Write tool. The wording, the figures and the symbols stay as the user wrote them (`references/interview-script-format.md`, The memo file).
2. A memo that answers two questions or more is divided by question. Each part goes into the memo file of its question. The procedure continues with the first question and says which questions the memo was divided into.
3. Read the stored files in full, before any question on the content of the answer. A file that does not exist is passed over:
   - `{CAREER}/sources/memo.md`, the user's memo about their work
   - every `{EP}/*.answers.md` and `{EP}/candidates.md`
   - the career map and the documents under `{CAREER}/sources/`
   - the episode records
   - the records under `{IV}/`

   The user's own texts are four in number. They are `sources/memo.md` and the answers files. They are also the rows of `candidates.md` with 本人 or メモ in the column 出典 and the memo files under `{IV}/`. The quotation lines of these files are left out.

   A template that takes an event of the user's work needs the section Answers on an experience first. These templates are `episode` and `failure`. The elements `episode`, `strength_episode` and `example` of the other templates take an event as well.
4. Fill each element that the memo leaves empty. Take the sentences that the Build list selects and the sentences of the user's own texts that fit the column `Holds`. A limit that the Build list sets on an element applies to both. Append each one to the memo file as a quotation line (`references/interview-script-format.md`, The memo file). A quotation is one sentence or one bullet line copied word for word. It comes from one place. That place is a row of the map or a document or a record. It can also be an answers file or a row of `candidates.md`. A row with 本人 and no episode is appended as a paragraph of its own. So is a sentence of the memo file of another answer. A sentence about one job is never joined to a sentence about another job.
5. A Build list can leave a choice among several rows or records. When the request settles none, take the newest one that holds a figure. For `strength` of `self_intro`, take the newest one that tells the user's part in the work. The reply of Step 7 names the choice and the others in one line.
6. An element that is the user's own has no point when neither the user's own texts nor a stored answer fills it. Step 4 asks for it.

A file outside the folders of the section Data layout is no material. The user can hand over its text as a memo.

### Step 2 Sort

1. Cut the memo into points. A point is one fact, one reason or one wish, in the user's wording. Cutting a line in two is allowed. Rewording is not.
2. Give each point to the element of the template that it belongs to, by the column `Holds`. A point that fits no element stays in the memo alone.
3. The result goes into the record of Step 5. Show it as a table of the elements and their points when the user asks for it.

### Step 3 Find

List what the answer lacks, from the record as sorted and from the stored files. Before an item goes on the list, look for its answer in the texts of Step 1. A sentence that gives the answer is appended as Step 1, item 4 says. The item then stays off the list. The list holds two kinds of item.

| Kind | An item is | Its question |
|---|---|---|
| A missing element | A required element with no point whose key `left_out` lacks | The column `Question when the memo lacks it` of the template |
| A check | A row of the table Checks that applies to the template, whose column `Finds` holds for the memo, and whose key `settled` lacks | The column `Question` of the check |

- The braces in a question are filled with the user's own words, a quotation or a count:

  | Brace | Filled with |
  |---|---|
  | `{質問}` | The question |
  | `{要点}` | The point as the user wrote it |
  | `{求人の記載}`, `{資料の記載}` | The sentence of the posting check or of the research report, word for word |
  | `{n}` | A count of the record |
  | `{種類}` | One of the labels that the row of the check gives |

- The check `differs` reads the other records under `{IV}/common/` and under the same posting. It also reads the episode records in `episodes` and the career map.
- The checks `any_company`, `job_requirement`, `stated_on_page`, `off_requirement` and `no_experience` read the posting check and the research report. They are left out for an answer under `common`.
- A check holds when its column `Finds` is true of the points as written. A doubt is no finding: when it is unclear whether a check holds, the check is left out.
- The order of the list: `off_question`, the missing elements in the order of the template, and the other checks in the order of the table.

With an empty list, go to Step 5.

### Step 4 Ask

1. Take the first five items of the list. The others are left for a later sitting, and the reply of Step 7 gives their count.
2. While the record holds a point for one required element or more, the questions wait for the draft. Go to Step 5. The reply of Step 7 shows the draft and puts the questions under it.
3. Send the count and the three answers in a plain message, once per sitting:

   ```text
   「{質問}」の回答のために、{n} 点伺います。箇条書きのままで構いません。話さないと決めている点は「話さない」、あとで答えたい場合は「あとで」、途中でやめるときは「中断」と入力してください。
   ```

4. The questions go out as numbered lines, three at most in one message. The next three follow the answer. A user can ask for one question per message. That form then holds for the rest of the session (`references/episode-interview-rules.md`, The unit of the questions).
5. Append each answer to the memo file when it arrives, as the user wrote it, and close the item by the answer:

   | Answer | A missing element | A check |
   |---|---|---|
   | Content | The points of the answer go to the element | The points are added or replaced as the user says |
   | 話さない, 覚えていない | The key goes to `left_out` | |
   | このままにする, 話さない | | The key goes to `settled` |
   | あとで | Stays open | Stays open |
   | 中断 | Stays open. Go to Step 5 with what has arrived, write the record and close with the paths | The same |

6. A question is asked once. An answer that leaves the element empty closes nothing: the element stays open and the reply of Step 7 names it. The count stated is the count asked.
7. After an answer, the next message is the next question, with no praise and no comment on the answer.

### Step 5 Record

1. Write `{IV}/{scope}/{question id}.json` with the Write tool, by `references/interview-script-format.md`. Each point keeps its figures, its Latin and katakana words and its names in the user's form. `episodes` lists the stored episodes that the memo quotes.
2. Validate. Pass as a further `--memo` the answers file of each episode in `episodes`. Pass each file under `{CAREER}/sources/` that the memo quotes in the same way, `memo.md` included:

   ```bash
   python {SKILL_DIR}/scripts/validate_script.py {IV}/{scope}/{question id}.json --memo {IV}/{scope}/{question id}.memo.md [--memo {EP}/{episode id}.answers.md ...] [--memo {CAREER}/sources/{name}.md ...]
   ```

   | Result | Action |
   |---|---|
   | ERROR on a field rule | Correct the record and run the script again |
   | ERROR on an item absent from the memo | Rewrite the point in the user's form and run the script again. When the point needs an item the memo lacks, ask the user for it in a plain message, append the answer and run the script again |
   | WARN on a required element that is open | Kept. The reply of Step 7 names the element |
   | PASS | Go on |

### Step 6 Script

1. Write `{IV}/{scope}/{question id}.md` with the Write tool, in the form of `references/interview-script-format.md` and by the rules of `references/spoken-style.md`.
   - **台本.** The elements in the order of the template, each from its points. An element in `left_out` and an open element are left out. One sentence or more per line.
   - **The Build list of the template.** Write its fixed lines as they stand. Give each element the number of sentences that the list states. Put the content that the list moves out of 台本 under 追加で聞かれたら. This includes a whole element such as `result` of `career_summary`. Such a point is kept in the record.
   - **Sentences of the user's documents.** A quotation from a 職務経歴書 is written for the eye: nouns in a row, 「・」 and brackets. Recast it as spoken sentences with one point each (`references/spoken-style.md`, From a memo to lines). Its figures and names stay in their form.
   - **The length.** The range is 250 to 300 characters a minute for `seconds`. Content beyond the range moves to 追加で聞かれたら, in this order: the optional elements, the second example or figure of an element, and the detail of the circumstances. The first sentence of each required element stays. A script below the range stays short: nothing is added to reach a length.
   - **要点.** One line for each element that 台本 speaks, seven at most: the key words of the element in the user's wording, in the order spoken.
   - **追加で聞かれたら.** One `### ` line for each follow-up question whose answer the memo or a record of `episodes` holds, with the answer as spoken lines under it. The content moved out of 台本 goes here under the question 「{その内容}について、もう少し詳しく教えてください。」 For a stored episode with a deep dive, the questions are those of the rounds whose fields hold an answer (`references/procedure-episode-deep-dive.md`, The questions). A follow-up question without an answer in the files gets no line.
2. Validate. For an answer under a posting id, pass the posting check and the research report as `--target`:

   ```bash
   python {SKILL_DIR}/scripts/validate_script.py {IV}/{scope}/{question id}.json --memo {IV}/{scope}/{question id}.memo.md [--memo ...] --script {IV}/{scope}/{question id}.md [--target {posting-check.json}] [--target {report.ja.md}]
   ```

   | Result | Action |
   |---|---|
   | ERROR on the form of the script | Correct the script and run the script again |
   | ERROR on a figure, a word or a name absent from the memo | Rewrite the sentence in the user's form. When the sentence needs the item, ask the user for it, append the answer to the memo and run the script again |
   | ERROR or WARN on wording | Rewrite the sentence by `references/spoken-style.md`. A sentence that the user wrote in Step 7 stays, and the warning is shown |
   | WARN on a word that comes from a target alone | Keep it when it is the company's own term, and name the file it comes from in the reply |
   | WARN on the length | Above the range: move content by the order of item 1. Below the range: keep, and state the count in the reply |
   | PASS | Go on |

### Step 7 Reply

1. The reply gives, in this order:
   - the lines under 台本, as written
   - one line with the count of characters of 台本 and the seconds of the record: 「{n} 字、目安 {秒} 秒」. The run of `validate_script.py` in Step 6 prints both values
   - one line for a choice of Step 1, where one was made: 「{要素}は{選んだ仕事または記録}から取りました。ほかの候補: {候補}」. `{要素}` is the name of the element in the template
   - the path of the script file, with the note that 要点 and 追加で聞かれたら are in it
   - while an item of Step 3 is open: the count line of Step 4 and three questions at most as numbered lines
   - with no item open: the request to read the script aloud (section Reading aloud, item 1)

   The reply ends there. A line that another step or section gives to this reply counts toward the three lines of principle 10. The points left out, the memo points outside the script and the result of `validate_script.py` are in the files. A validation that still fails takes one of the three lines, with the count of its errors. Its messages are shown when the user asks. The advice on use and the count of the questions without a script belong to the closing reply of item 4.

2. With no item open, one AskUserQuestion takes up what comes next. It goes out after the user has answered the request to read the script aloud and the section Reading aloud has no question left. A user who goes on without a reading gets it at once. Question: 台本に直したい点がなければ、次の進め方を選んでください。直したい点がある場合は「その他」にご記入ください。 Options:
   - 次の質問へ進む（{質問}）, while the section "Several questions" has a question left
   - 3 つの回答のつながりを確かめる, offered under two conditions. The scope has a script for each of 転職理由, 志望理由 and 将来ビジョン. Its story file is missing, holds an `open` link or is older than one of these records
   - ここで終える

3. Step 4, item 5 handles an answer to the questions. A correction goes into the memo file before anything changes. The record and the script are then updated. Both validations run again, and the reply of item 1 is sent again.

   | The correction | What changes |
   |---|---|
   | A sentence of 台本 rewritten by the user | The line takes the user's sentence as written. A warning on its wording is shown and the sentence stays |
   | A fact added, removed or changed | The memo gains the paragraph, the record changes, and the script follows |
   | Another length | `seconds` changes, and Step 6 runs again |
   | Another element to leave out or to restore | `left_out` changes, and Step 6 runs again |

4. The closing reply says how the script is used, once per session:

   ```text
   本番では台本を暗記せず、「要点」の行だけを手がかりに話す練習をおすすめします。
   ```

   One more line gives the count of the core questions that have no script yet, while there is one. The status script gives them. The list is shown when the user asks for it:

   ```text
   台本のない定番の質問は {n} 問です。
   ```

## Several questions

A request for the standard questions as a whole (「定番の質問を準備したい」「よく聞かれる質問の回答を作りたい」) prepares one answer per sitting.

1. Run the status script and take the questions under 台本のない定番の質問（共通）, in the order of the catalog. The questions under 台本のない定番の質問（応募先ごと） follow when a posting check is stored. A request with a posting starts with the questions of the table Final checklist of the catalog. They keep the order of that table, and the other core questions come after them.
2. One AskUserQuestion offers the first three and ほかの質問を表示する while more remain. Question: どの質問から作りますか？ With one question left there is no question.
3. Run Steps 0 to 7 for the question. The question of Step 7 offers the next one.
4. From the second answer on, the check `differs` compares each answer with the stored ones. The answers to 転職理由, 志望動機 and キャリアプラン are compared with each other. Once the three have scripts, the question of Step 7 offers the section The story of three answers.

The order of the catalog is the order of an interview. It is no ranking, and the user can take the questions in any order.

## Reading aloud

The catalog holds the points that a user confirms after reading a script aloud (`references/interview-question-templates.md`, Self-checks). This section requests the reading and records what the user reports.

1. A script with no open item is ready to be read aloud. The reply of Step 7 then ends with this request. Its numbered lines are the rows of the table Self-checks that apply to the template. They keep the order of the table:

   ```text
   台本を声に出して読み、時間を計ってください。読み終えたら、かかった時間と、次のうち当てはまる番号を送ってください。言いにくい箇所は、言いやすい言葉に直して送ってください。
   1. {自分で確かめる点}
   2. {自分で確かめる点}
   ```

2. The report can arrive in any later message or session: 「自己紹介を読んだ。58 秒。1 と 3」. Identify the answer by Step 0. A sentence that the user rewrote is a correction (Step 7, item 3). It is applied before anything else.
3. Write `read_aloud` into the record (`references/interview-script-format.md`, Reading aloud) and set `schema_version` to `"1.1"`:
   - `date`: the day of the report
   - `seconds`: the time the user gave, in seconds. `null` when the user gave none
   - `confirmed`: the keys of the numbers the user gave. 「すべて」 stands for every row that was sent

   Run `validate_script.py` as Step 5 does.
4. Reply with the figures and with what is left, in this order:
   - one line: 「計った時間 {n} 秒、目安 {秒} 秒」. A warning on the `Limit` of the template adds 「上限の {上限} 秒を超えています」
   - while the measured time is above `seconds` of the record, one question: 「目安より {差} 秒長くなりました。台本を短くしますか。目安の時間を変えますか。」
   - while a row that was sent is absent from `confirmed`, one question on the first such row: 「「{自分で確かめる点}」が残っています。台本のどこを直しますか。直したい内容を教えてください。」

   The procedure proposes no content for either question. An answer is a correction of Step 7, item 3.
5. A change to 台本 after the reading sets `read_aloud` to `null`. The reply of Step 7 asks for the reading again with the request of item 1.
6. The reading of the user decides. A row stays out of `confirmed` until the user gives its number, whatever the points of the record hold.

## The story of three answers

The answers to 転職理由, 志望理由 and 将来ビジョン tell why the user changes jobs. Their templates are `leaving_reason`, `motivation`, and `career_plan` or `after_joining`. This section lays them side by side, and the user says whether each one leads to the next. The story file keeps the user's answers (`references/interview-script-format.md`, The story file). The sources of the links are in the Build lists of `leaving_reason` and `career_plan` (`references/interview-question-templates.md`).

It runs on a request (「一貫性を確かめたい」「ストーリーがつながるか確認したい」「3 つの回答のつながりを見て」), from the question of Step 7 and from the final checklist.

1. Decide the scope: the posting id of the request, or `common`. Take one answer for each role. An answer in the folder of the scope comes before one in `common`. For 将来ビジョン the questions are tried in the order of the row 将来ビジョン of the table Final checklist.
2. A role without a script stops the section. Tell the user which answer is missing and offer to write it by Steps 0 to 7.
3. Send the three answers and the three links in one message. Each answer is one line: its name and the points named below, in the user's wording.

   | Brace | Point |
   |---|---|
   | `{転職で実現したいこと}` | Point 1 of `next` of the 転職理由. With none, point 1 of `conclusion` |
   | `{今の職場の事情}` | Point 1 of `background` of the 転職理由. With none, point 1 of `conclusion` |
   | `{この会社の点}` | Point 1 of `why_company` of the 志望理由. With none, point 1 of `conclusion` |
   | `{将来の姿}` | Point 1 of `vision` of a `career_plan` answer, or of `conclusion` of an `after_joining` answer |

   ```text
   3 つの回答のつながりを確かめます。それぞれ「つながる」「つながらない」「あとで」のいずれかで答えてください。
   1. 転職理由の「{転職で実現したいこと}」は今の（前の）職場では実現できず、志望理由の「{この会社の点}」があるこの会社では実現できる、という話になっていますか。
   2. 志望理由の「{この会社の点}」でこの会社に入り、入社後は「{将来の姿}」を実現したい、という話になっていますか。
   3. 将来の「{将来の姿}」は、「{今の職場の事情}」という事情があるために今の（前の）職場では実現できない、という話になっていますか。
   ```

4. Set the state of each link by the answer:

   | Answer | `state` | Next |
   |---|---|---|
   | つながる | `connected` | |
   | あとで | `open` | |
   | つながらない | `open` | Item 5 |

5. For each link that fails, ask in one plain message:

   ```text
   {番号} がつながらない点について伺います。回答を直す場合は、直す回答と内容を教えてください。事情を補う場合は、つながらない理由になった出来事や事情を教えてください。ご自身に足りなかった点が理由の場合は、それも含めてください。
   ```

   | The user gives | What happens |
   |---|---|
   | A change to one answer | A correction of Step 7, item 3, for that answer. The link is then asked once more with its line of item 3 |
   | A circumstance | It is appended to the memo of the answer that the link leads to, as the user wrote it. The script of that answer gains one `### ` line under 追加で聞かれたら with the question below. The circumstance follows as spoken lines. Both validations of that answer run again. The state becomes `supplemented` |
   | Neither | The state stays `open` |

   | Link | Memo and script that take the circumstance | Question under 追加で聞かれたら |
   |---|---|---|
   | `leaving_to_motivation` | 志望理由 | 転職理由と志望動機は、どうつながりますか。 |
   | `motivation_to_vision` | 将来ビジョン | 志望動機と、入社後に実現したいことは、どうつながりますか。 |
   | `vision_to_leaving` | 転職理由 | 将来実現したいことは、今の職場では実現できないのですか。 |

   The circumstance is the user's own account, the user's own shortcoming included. The procedure proposes neither a circumstance nor a change to an answer.
6. Write `{IV}/{scope}/story.json` with the Write tool and validate it:

   ```bash
   python {SKILL_DIR}/scripts/validate_story.py {IV}/{scope}/story.json
   ```

   | Result | Action |
   |---|---|
   | ERROR | Correct the file and run the script again |
   | WARN on an `open` link | Kept. The reply shows the link with its state |
   | WARN on an answer that changed after the story | Ask the links that the answer belongs to once more, by item 3 |
   | PASS | Go on |

7. Reply with one line per link, 「{つながりの名前}: {つながる／事情を補った／これから確かめる}」, and the path of the story file.
8. A later change to one of the three answers leaves the story file older than the record. `validate_story.py` and the final checklist report it, and the links of that answer are asked once more.

## The final checklist

One command prints what the stored files hold for the interview of one scope. It also prints what they lack (`references/interview-script-format.md`, The final checklist).

1. Decide the scope: the posting id of the request. A request without one gets one AskUserQuestion when `{IV}` holds folders of postings. It offers up to three of the folders and 応募先を決めずに確認する, which is `common`. Question: どの応募先の準備を確認しますか？ With no such folder the scope is `common`.
2. Run the script. Leave `--talks` out for `common`:

   ```bash
   python {SKILL_DIR}/scripts/interview_status.py {IV} --checklist {scope} --talks {TALKS}
   ```

3. Reply with the count and the top two lines under 残っている項目. Add the request that starts the part of the top line:

   ```text
   残っている項目は {n} 件です。
   ```

   With none left the reply is 「残っている項目はありません。」. The whole output is shown when the user asks for it. The output may hold the block 読み取れなかった項目. Then the reply gives the first three of its lines in place of the count. The files of the block are repaired before the count is read.
4. Each line leads to one part:

   | Code of the line | Part |
   |---|---|
   | `no_script`, `open_element` | Steps 0 to 7 for the question of the item |
   | `not_read`, `changed_after_read`, `over_limit`, `self_checks_open` | The section Reading aloud |
   | `no_story`, `story_error`, `link_open`, `story_changed` | The section The story of three answers |
   | `few_questions` | Step 4 for the reverse questions, with the question of the check `few_questions` |
   | `no_mock` | The mock interview (`references/procedure-episodes.md`, Part 5) |

5. The checklist states what the files hold. Judging the answers and forecasting the interview stay out of the reply.

## Answers on an experience

The templates `episode` and `failure`, and the elements `episode`, `strength_episode` and `example` of the other templates, take one event of the user's work.

1. Run `python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json` and read the records of the stored episodes. Leave `--map` out while `{CAREER}/map.json` is absent.
2. One AskUserQuestion offers up to three events whose theme or content fits the question. It also offers 新しい出来事で答える. The stored episodes come first. Each is shown by its headline. The events that the user's own texts tell follow. Each is shown by its line. Question: どのエピソードで答えますか？ A memo file that already tells the event skips the question. A search that does not find any event skips it too.
   - **Template `failure`.** An event is offered when its record has the theme `failure`. It is also offered when the user's own text marks it with regret or with a fault of their own. The user's own cause is written when the user's text states it. When the text lacks it, the user gets one question about it. This is the question of `cause`. Where `cause` already holds the circumstance, it is the question of the check `others_fault`.
   - **`scene` of the template `weakness`.** The scene is one that the user's own text describes as their own weakness. No event is offered for it. The weakness itself comes from a sentence in which the user calls it their weakness. Without such a sentence the question of `conclusion` asks for it.
3. A record that `episode_status.py` marks 仕事全体をまとめた記録 holds several pieces of work. Ask which one the answer tells, in a plain message: 「{見出し}の中で、この質問に答える出来事を一つ教えてください。」 The answer goes into the memo, and the script tells that one piece of work.
4. Append the fields of a stored episode that the answer uses to the memo. Each goes in as a quotation line with the episode id. The elements of the template `episode` take the fields named in its table: `situation` from `period`, `situation` and `role`, `task` from `task`, `action` from the actions and `result` from `result`. The definitions of SITUATION, TASK, ACTION and RESULT are those of `references/procedure-episode-organize.md`.
5. A field that the record lacks is asked with the question of the element. The answer goes into the memo of this answer. The record is left unchanged. The closing reply gives the request that adds the field to the episode: 「{出来事}の件を深掘りして」.
6. An event of the user's own texts has its sentences appended to the memo file as item 4 of Step 1 says. The answer is then built from the memo by Steps 2 to 4. The same holds with no event found and with 新しい出来事で答える. The closing reply gives the request that stores the event as an episode: 「エピソードを整理したい」.
7. The script speaks the episode in the order of the template: what the episode is, SITUATION, TASK, ACTION and RESULT, and then what the user learned. The reasons and the difficulties of the deep dive go under 追加で聞かれたら.
8. An item in `confidential` of the record is replaced by its stored wording in the script.

The notes of the preparation for one posting (`references/procedure-episodes.md`, Part 3) stay as they are. They hold the episode for one criterion of one posting. The script holds the answer to one question.

## Answers for one posting

An answer under a posting id names the company and the posted job: 志望動機, what the user wants to do after joining, the reverse questions and each row of the question table.

1. Read `posting-check.json` of the posting and the newest `report.ja.md` of the company. Without a research report, the posting check alone is read, and the reply of Step 7 says that 「{会社名} の企業研究をして」 adds the company's own statements.
2. A statement of the company is shown to the user as a quotation with the file it comes from. The user's reason for choosing the company is the user's own. Where the user's own texts lack it, it is asked with the questions of the template `motivation`.
3. A word of the script that the memo lacks and a target file holds is reported as a warning by the validator. It stays when it is the company's own term.
4. For the reverse questions, show 面接で確かめる点 of the research report and 未確認の項目 of the posting check as material. The user picks from them or writes other questions. The checks `stated_on_page` and `terms_only` apply.
5. The written 志望動機 of an application document is outside this procedure (`references/procedure-documents.md`). The spoken answer is written from the memo.

## What the procedure never does

- It never writes an answer for the user without a memo or an answer of the user behind each fact.
- It never supplies a strength, a weakness, a reason to leave or a reason to apply. It asks.
- It never rates an answer or predicts how an interviewer will receive it.
- It never writes a script for use during an interview. A script is prepared before the interview, and the mock interview is answered from memory (`references/procedure-episodes.md`, Part 5).
- It never requests the current salary. A memo may state it, and the files keep the memo as given.
- It never confirms a self-check or a link of the story in the user's place.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path interview`, `--path episodes` and `--path career` print the directories |
| `scripts/interview_status.py` | `{interview directory} [--json]`. Lists the files and the reading aloud of every answer. Also lists the story file of each scope and the core questions without a script. `--checklist {scope} [--talks {talks directory}]` prints the final checklist of one scope |
| `scripts/validate_story.py` | `{story.json} [--json]`. Checks the story file and the answer records it refers to |
| `scripts/validate_script.py` | `{record.json} --memo {memo.md} [--memo {file} ...] [--script {script.md} [--target {file} ...]] [--json]`. Checks the record against the memo, and the script against the record, the memo, the wording table and the length |
| `scripts/interview_catalog.py` | Read by `validate_script.py` and `interview_status.py`. It loads the five tables of the catalog and the wording table |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stored episodes for an answer on an experience. With `--map` it marks a record that sums up a whole job |

## References

| File | Holds | Read at |
|---|---|---|
| `references/interview-question-templates.md` | The tables of the catalog and the Build lists of the templates | Steps 0 to 3 and 6, Reading aloud, The story of three answers |
| `references/spoken-style.md` | The rules of spoken wording, the conversion from a memo to lines, the length, and the wording table | Step 6 |
| `references/interview-script-format.md` | The memo file, the answer record with `read_aloud`, the script, the story file, the validations and the output of the final checklist | Steps 1, 5 and 6, Reading aloud, The story of three answers, The final checklist |
| `references/episode-interview-rules.md` | The unit of the questions and the conduct of the interviewer | Step 4 |
| `references/question-protocol.md` | One question per AskUserQuestion call and the check before asking | Steps 0, 4 and 7 |
| `references/episode-format.md` | The fields of an episode record | Answers on an experience |
| `references/posting-check-format.md` | The posting id and the fields of a posting check | Answers for one posting |
| `references/pii-boundary.md` | That `interview/` stays in the main session | Every step |

## Sources

This procedure states no fact of its own about interviews or about speech. The sources of the templates, the questions and the checks are in `references/interview-question-templates.md`. The sources of the rules of wording, of the length and of the advice against memorising are in `references/spoken-style.md`. The sources of the size of a sitting and of the conduct of the interviewer are in `references/episode-interview-rules.md`.
