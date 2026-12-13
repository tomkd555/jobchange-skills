# Answer script procedure

Turns what the user wants to say in answer to one interview question into a script in spoken Japanese. The user hands over a memo: bullet points, fragments or notes. The procedure sorts the points of the memo into the elements of the answer template, asks the user for what the answer lacks, and writes the answer as lines to say aloud, with cue lines and lines for follow-up questions. A script checks the record and the script against the memo.

The procedure runs in the main session, on its own request (「自己紹介を台本にして」「転職理由の答えを作りたい」「このメモを面接で話せる形にして」) or from the interview preparation (`references/procedure-interview-prep.md`).

| The request brings | The procedure writes |
|---|---|
| A question and a memo | The memo file, the answer record and the script of that question |
| A question alone | The same, after the questions of Step 4 |
| A memo alone | The same, after the question is identified in Step 0 |
| The standard questions as a whole | One answer at a time, by the section "Several questions" |

## Principles

1. **The procedure adds the words of a sentence and no fact.** A period, a figure, a role, a name, a result, a reason, a feeling and a wish come from the memo, from a document the user handed over or from a stored answer of the user. The conversion adds particles, predicates, polite endings and connectives (`references/spoken-style.md`, From a memo to lines). `scripts/validate_script.py` compares the record and the script with the memo.
2. **What an answer lacks is asked.** A required element that the memo leaves empty, and a point that a check finds, become one question each to the user. The procedure never proposes the content of an answer, and no question states a figure, a name or a detail that the user has not given (`references/episode-interview-rules.md`, Conduct of the interviewer).
3. **No model answer and no rating.** A template names the parts of an answer. No reply rates the memo, the answer or the user, compares the answer with another person's, or says what an employer wants to hear. A reply states what the answer holds and what it lacks.
4. **The STAR records are read and never rewritten.** An answer on an experience takes its content from a stored episode record in the order SITUATION, TASK, ACTION and RESULT. This procedure writes nothing under `episodes/`. A fact that the record lacks is added by the two episode procedures.
5. **The script is for saying aloud and not for memorising.** 台本 is the full text, for reading aloud and timing. 要点 is the cue lines that the user keeps (`references/spoken-style.md`, The script is not memorised).
6. **Small sittings.** One sitting asks five questions at most for one answer, states the count first and ends with stored files. The user can close any question with 話さない, あとで or 中断.
7. **The user decides what is said.** An element closed with 話さない stays out of the script and is never asked again. A warning of the validator on wording is shown, and a sentence that the user wrote stays as the user wrote it.
8. **Everything runs in the main session.** The memo, the record and the script are personal information. No agent receives them (`references/pii-boundary.md`).

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/interview/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/interview/{scope}/{question id}.memo.md` | What the user wants to say, as the user wrote it, with each later answer and correction appended | main session |
| `career-private/interview/{scope}/{question id}.json` | The answer record: the points of the memo sorted into the elements of the template | main session |
| `career-private/interview/{scope}/{question id}.md` | The script: 台本, 要点 and 追加で聞かれたら | main session |
| `career-private/episodes/{episode id}.json`, `.answers.md` | The STAR record of an episode and the user's answers behind it | read here |
| `career-private/career/map.json`, `career-private/career/sources/` | The career map and the user's documents | read here |
| `career-private/talks/{posting id}/questions.md` | The question table of one posting | read here for a `Q` id |
| `companies/{company slug}/postings/{posting id}/posting-check.json` | The posting | read here for an answer for one posting |
| `companies/{company slug}/research/{YYYYMMDD}/report.ja.md` | The research report of the company | read here for an answer for one posting |

`{scope}` is `common` or a posting id, and `{question id}` is an `S`, a `Q` or an `X` id. `references/interview-script-format.md` is the specification of the three files.

In the commands below, `{IV}` = `{DATA_ROOT}/career-private/interview`, `{EP}` = `{DATA_ROOT}/career-private/episodes` and `{CAREER}` = `{DATA_ROOT}/career-private/career`. Create `{IV}/{scope}/` on the first write.

## From a memo to a script

| Stage | What happens | Where the rule is |
|---|---|---|
| Sort | Each point of the memo goes to one element of the template, in the user's wording | `references/interview-question-templates.md`, Templates |
| Find | The required elements without a point, and the points that a check finds, are listed | `references/interview-question-templates.md`, Templates and Checks |
| Ask | Each item of the list is one question with fixed wording. The answer is appended to the memo | Step 4 |
| Write | The points become spoken sentences in the order of the template. What exceeds the length moves to 追加で聞かれたら | `references/spoken-style.md` |
| Check | The record and the script are compared with the memo, the wording table and the length | `references/interview-script-format.md`, Validation |

## Steps

| Step | What the main session does | Fixed wording |
|---|---|---|
| 0 Question | Identifies the question, the scope and the length | See "Step 0" |
| 1 Memo | Takes the memo and stores it unchanged | See "Step 1" |
| 2 Sort | Sorts the points into the elements and shows the table | |
| 3 Find | Lists what the answer lacks | The tables of the catalog |
| 4 Ask | Asks five questions at most | The questions of the catalog |
| 5 Record | Writes and validates the record | |
| 6 Script | Writes and validates the script | |
| 7 Reply | Shows the script and what it lacks, and takes corrections | See "Step 7" |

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

### Step 1 Memo

1. A memo that came with the request is taken as it is. Otherwise send the briefing in a plain message. The second sentence quotes the cell `Intent the source states` of the question and is left out when the cell holds none:

   ```text
   「{質問}」への回答を作ります。この質問について、転職の面接ガイドは「{意図の引用}」と説明しています。
   話したい内容を、箇条書きやメモのままで送ってください。文章になっていなくて構いません。音声入力のままでも大丈夫です。メモがない場合は「ない」と入力してください。足りない点をこちらから伺います。
   ```

2. For a template that takes an event of the user's work (`episode`, `failure`, and the elements `episode`, `strength_episode` and `example` of the other templates), read the section "Answers on an experience" before the briefing.
3. Append the memo to `{IV}/{scope}/{question id}.memo.md` with the Write tool, as the user wrote it: the wording, the figures and the symbols unchanged (`references/interview-script-format.md`, The memo file). The answer ない adds nothing to the file.
4. A memo that answers two questions or more is divided by question. Each part goes into the memo file of its question, and the procedure continues with the first. Say which questions the memo was divided into.

### Step 2 Sort

1. Cut the memo into points. A point is one fact, one reason or one wish, in the user's wording. Cutting a line in two is allowed. Rewording is not.
2. Give each point to the element of the template that it belongs to, by the column `Holds`. A point that fits no element stays in the memo alone.
3. Show the result as a table, with the label of each element and its points. An element without a point shows まだありません.

   ```text
   | 要素 | メモの内容 |
   |---|---|
   | 転職の理由 | 設計の段階から関わりたい |
   | きっかけになった事実 | 今は運用が中心／設計は別の部署が決める |
   | 自分で試したこと | まだありません |
   | 次の職場で実現したいこと | 設計と運用の両方を担当できる仕事 |
   ```

### Step 3 Find

List what the answer lacks, from the record as sorted and from the stored files. The list holds two kinds of item.

| Kind | An item is | Its question |
|---|---|---|
| A missing element | A required element with no point whose key `left_out` lacks | The column `Question when the memo lacks it` of the template |
| A check | A row of the table Checks that applies to the template, whose column `Finds` holds for the memo, and whose key `settled` lacks | The column `Question` of the check |

- The braces in a question are filled with the user's own words or with a quotation: `{質問}` with the question, `{要点}` with the point as the user wrote it, `{求人の記載}` and `{資料の記載}` with the sentence of the posting check or of the research report, word for word.
- The check `differs` reads the other records under `{IV}/common/` and under the same posting, the episode records in `episodes` and the career map. The checks `any_company`, `job_requirement` and `stated_on_page` read the posting check and the research report, and they are left out for an answer under `common`.
- A check holds when its column `Finds` is true of the points as written. A doubt is no finding: when it is unclear whether a check holds, the check is left out.
- The order of the list: `off_question`, the missing elements in the order of the template, and the other checks in the order of the table.

With an empty list, go to Step 5.

### Step 4 Ask

1. Take the first five items of the list. The rest stay open, and the reply of Step 7 names them.
2. Send the count and the three answers in a plain message, once per sitting:

   ```text
   足りない点を {n} 点伺います。話さないと決めている点は「話さない」、あとで答えたい場合は「あとで」、途中でやめるときは「中断」と入力してください。
   ```

3. With two questions or more, the user chooses the unit once per session (`references/episode-interview-rules.md`, The unit of the questions). In the single form each question is one message. In the block form the questions go out in one message as numbered lines.
4. Before the question of a missing element, look for its content in the stored files: the career map and the documents under `{CAREER}/sources/`, and the episode records with their answers files. When a sentence of the user fits the element, show it in one AskUserQuestion in place of the question. Question: 「{要素}」について、{書類名または エピソード ID}に「{引用}」とあります。この回答に使いますか？ Options: 使う／別の内容を話す／話さない. 使う appends the sentence to the memo as a quotation line (`references/interview-script-format.md`, The memo file). 別の内容を話す is followed by the question of the element.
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
2. Validate. Pass the answers file of each episode in `episodes`, and each document under `{CAREER}/sources/` that the memo quotes, as a further `--memo`:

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
   - the script: 台本, 要点 and 追加で聞かれたら, as written
   - the count of characters of 台本 and the range of its length
   - 不足している点: the required elements that are open, and the checks left open, each with its label
   - 話さないと決めた点: the elements in `left_out` and the checks in `settled`. An interviewer may ask about them
   - 台本に入れていないメモ: the points that fit no element
   - the result line of `validate_script.py`
   - the paths of the three files

   It then says how the script is used:

   ```text
   台本は声に出して読み、時間を計ってください。言いにくい箇所は、言いやすい言葉に直して送ってください。本番では台本を暗記せず、「要点」の行だけを手がかりに話す練習をおすすめします。
   ```

2. One AskUserQuestion. Question: 台本に直したい点がなければ、次の進め方を選んでください。直したい点がある場合は「その他」にご記入ください。 Options:
   - 足りない点に答える（{n} 点）, while an item of Step 3 is open
   - 次の質問へ進む（{質問}）, while the section "Several questions" has a question left
   - ここで終える

3. A correction written through Other is appended to the memo file before anything changes. Then the record and the script are updated, both validations run again, the changed lines are shown and the question is asked again.

   | The correction | What changes |
   |---|---|
   | A sentence of 台本 rewritten by the user | The line takes the user's sentence as written. A warning on its wording is shown and the sentence stays |
   | A fact added, removed or changed | The memo gains the paragraph, the record changes, and the script follows |
   | Another length | `seconds` changes, and Step 6 runs again |
   | Another element to leave out or to restore | `left_out` changes, and Step 6 runs again |

4. The closing reply names the questions of the catalog that have no script yet, from the status script, and gives requests such as 「志望動機の台本を作りたい」 and 「アクメクラウドの模擬面接をして」 as examples.

## Several questions

A request for the standard questions as a whole (「定番の質問を準備したい」「よく聞かれる質問の回答を作りたい」) prepares one answer per sitting.

1. Run the status script and take the questions under 台本のない定番の質問（共通）, in the order of the catalog. While a posting check is stored, the questions under 台本のない定番の質問（応募先ごと） follow.
2. One AskUserQuestion offers the first three and ほかの質問を表示する while more remain. Question: どの質問から作りますか？ With one question left there is no question.
3. Run Steps 0 to 7 for the question. The question of Step 7 offers the next one.
4. From the second answer on, the check `differs` compares each answer with the stored ones. The answers to 転職理由, 志望動機 and キャリアプラン are compared with each other.

The order of the catalog is the order of an interview. It is no ranking, and the user can take the questions in any order.

## Answers on an experience

The templates `episode` and `failure`, and the elements `episode`, `strength_episode` and `example` of the other templates, take one event of the user's work.

1. Run `python {SKILL_DIR}/scripts/episode_status.py {EP}` and read the records of the stored episodes.
2. With stored episodes, one AskUserQuestion offers up to three whose theme or content fits the question, each by its headline, and 新しい出来事で答える. Question: どのエピソードで答えますか？ A memo that already tells the event skips the question.
3. For a stored episode, show the record under the four STAR labels and append the fields that the answer uses to the memo as quotation lines with the episode id. The elements of the template `episode` take the fields named in its table: `situation` from `period`, `situation` and `role`, `task` from `task`, `action` from the actions and `result` from `result`. The definitions of SITUATION, TASK, ACTION and RESULT are those of `references/procedure-episode-organize.md`.
4. A field that the record lacks is asked with the question of the element, and the answer goes into the memo of this answer. The record stays as it is. The reply of Step 7 names the field and the request that adds it to the episode: 「{episode id} を深掘りして」.
5. With no stored episode, or with 新しい出来事で答える, the answer is built from the memo by Steps 2 to 4. The reply of Step 7 says that the event can be stored as an episode with 「エピソードを整理したい」, so that the other answers and the preparation for one posting can use it.
6. The script speaks the episode in the order of the template: what the episode is, SITUATION, TASK, ACTION and RESULT, and then what the user learned. The reasons and the difficulties of the deep dive go under 追加で聞かれたら.
7. An item in `confidential` of the record is replaced by its stored wording in the script.

The notes of the preparation for one posting (`references/procedure-episodes.md`, Part 3) stay as they are. They hold the episode for one criterion of one posting. The script holds the answer to one question.

## Answers for one posting

An answer under a posting id names the company and the posted job: 志望動機, what the user wants to do after joining, the reverse questions and each row of the question table.

1. Read `posting-check.json` of the posting and the newest `report.ja.md` of the company. Without a research report, the posting check alone is read, and the reply of Step 7 says that 「{会社名} の企業研究をして」 adds the company's own statements.
2. What the company states is shown to the user as a quotation with the file it comes from. The user's reason for choosing the company is the user's own and is asked with the questions of the template `motivation`.
3. A word of the script that the memo lacks and a target file holds is reported as a warning by the validator. It stays when it is the company's own term.
4. For the reverse questions, show 面接で確かめる点 of the research report and 未確認の項目 of the posting check as material. The user picks from them or writes other questions. The checks `stated_on_page` and `terms_only` apply.
5. The written 志望動機 of an application document is outside this procedure (`references/procedure-documents.md`). The spoken answer is written from the memo.

## What the procedure never does

- It never writes an answer for the user without a memo or an answer of the user behind each fact.
- It never supplies a strength, a weakness, a reason to leave or a reason to apply. It asks.
- It never rates an answer or predicts how an interviewer will receive it.
- It never writes a script for use during an interview. A script is prepared before the interview, and the mock interview is answered from memory (`references/procedure-episodes.md`, Part 5).
- It never requests the name of the current employer or the current salary. A memo may state either, and the files keep the memo as given.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path interview`, `--path episodes` and `--path career` print the directories |
| `scripts/interview_status.py` | `{interview directory} [--json]`. Lists the memo, the record and the script of every answer, and the core questions without a script |
| `scripts/validate_script.py` | `{record.json} --memo {memo.md} [--memo {file} ...] [--script {script.md} [--target {file} ...]] [--json]`. Checks the record against the memo, and the script against the record, the memo, the wording table and the length |
| `scripts/interview_catalog.py` | Read by the two scripts above: the templates, the questions and the checks of the catalog, and the wording table |
| `scripts/episode_status.py` | `{episodes directory} [--json]`. Lists the stored episodes for an answer on an experience |

## References

| File | Holds | Read at |
|---|---|---|
| `references/interview-question-templates.md` | The templates, the questions with their intents, and the checks | Steps 0, 2 and 3 |
| `references/spoken-style.md` | The rules of spoken wording, the conversion from a memo to lines, the length, and the wording table | Step 6 |
| `references/interview-script-format.md` | The memo file, the answer record, the script and the validation | Steps 1, 5 and 6 |
| `references/episode-interview-rules.md` | The unit of the questions and the conduct of the interviewer | Step 4 |
| `references/question-protocol.md` | One question per AskUserQuestion call and the check before asking | Steps 0, 4 and 7 |
| `references/episode-format.md` | The fields of an episode record | Answers on an experience |
| `references/posting-check-format.md` | The posting id and the fields of a posting check | Answers for one posting |
| `references/pii-boundary.md` | That `interview/` stays in the main session | Every step |

## Sources

This procedure states no fact of its own about interviews or about speech. The sources of the templates, the questions and the checks are in `references/interview-question-templates.md`. The sources of the rules of wording, of the length and of the advice against memorising are in `references/spoken-style.md`. The sources of the size of a sitting and of the conduct of the interviewer are in `references/episode-interview-rules.md`.
