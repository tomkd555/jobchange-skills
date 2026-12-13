# Episode organisation procedure

Reads the user's 履歴書 and 職務経歴書 and builds the career map. It collects the events of the user's work as a list of candidates, one line each. It then records one candidate at a time in STAR order, from one account in the user's own words and from questions on what the account leaves open. The record holds the frame of the episode: the period, the situation, the role, the goal, the actions and the result. The questions on the reasons, the evidence and the other angles belong to the deep-dive procedure (`references/procedure-episode-deep-dive.md`), which runs later on a stored record. The parts of STAR keep the user's definitions:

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
| 1 Candidates | Lists events of the work, one line each | `episodes/candidates.md` |
| 2 Choice | Picks one candidate and its theme | |
| 3 Account | Tells the event once, from start to end | `episodes/{episode id}.answers.md` |
| 4 Open fields | Answers what the account left open, five questions at most | The same file |
| 5 Record | Reads the record and corrects it | `episodes/{episode id}.json` |
| 6 Next | Chooses the next candidate, the deep dive or the end | |

Step 0 runs once. Step 1 runs once and again on request. Steps 2 to 6 run once per episode. For one episode the user writes one account, answers five questions at most and reads one record.

## Principles

1. **The user's words are the only source of an episode's facts.** They are the user's account and answers and the sentences of the user's own documents that the user confirmed for the episode. The record takes each period, figure, role, name and result from the answers file. A value inferred beyond those words is asked as a question. A question states only the figures and names that the user has already said or that a document the user handed over holds, quoted word for word.
2. **The frame first, the depth later.** This procedure records the frame of an episode and stops. The deep dive is a second pass over the same event at a later time. The Critical Decision Method takes the person's own account of one incident first, with few questions, and uses it as the frame of the sweeps that follow [cdm]. A second interview brought back details that the first one lacked [odinot-2013]. Interviewers say that a candidate's own account usually holds the problem, the measure taken and the result, and that the rest has to be asked for [bizreach-sowa]. The frame is what the account holds.
3. **The account first, the open fields second.** The user tells the event once without interruption, and the questions that follow cover only the fields the account leaves open. A free account before the questions is the order of the cognitive interview and of the Behavioral Event Interview [ci-review, ci-meta, bei], and of the guidance for interviews of witnesses [abe].
4. **Many candidates, one line each.** A candidate costs the user one line. The list shows the whole career before any one event takes time, and the user chooses the order.
5. **Every step leaves a stored result.** Each answer is appended to a file when it arrives. The user can stop at any message, and a later session goes on from the files. A record of the frame is of use on its own: the notes for a posting can be written from it. When a long questionnaire was split into two parts, only half of the people invited to the second part completed it [andreadis-2020].
6. **Scripts check the result.** `scripts/validate_career_map.py` compares each quote of the career map with its source. `scripts/validate_episode.py` reports every figure and name of a record that the answers lack. `scripts/episode_status.py` lists the stage of every episode. The check of these files is these scripts alone.
7. **No rating.** No reply of this procedure rates a candidate, an episode or an answer. It gives no score, no grade, no judgement of good or bad and no model answer. The user chooses the candidates and their order.
8. **The answers are stored as the user gave them.** An employer name or a salary is never asked for. The user's own answers and documents may state either, and the files under `career/` and `episodes/` keep them unchanged. These files stay in the main session.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/career/sources/resume.md` | The text of the 履歴書 the user handed over, unchanged | main session |
| `career-private/career/sources/cv.md` | The text of the 職務経歴書, unchanged | main session |
| `career-private/career/sources/chronology.md` | The user's chronology in bullet points, and each addition or correction to the map, appended as the user wrote it | main session |
| `career-private/career/sources/{name}.{YYYYMMDD}.md` | An earlier version of a document, kept so that quotations confirmed from it still resolve | main session |
| `career-private/career/map.json` | The career map. Specification `references/career-map-format.md` | main session |
| `career-private/episodes/candidates.md` | The candidates: one row per event the user named, with the user's line unchanged, the map row and the episode recorded from it. Specification `references/episode-format.md` | main session |
| `career-private/episodes/{episode id}.answers.md` | The user's account and answers for one episode, unchanged, one answer per paragraph, in the order given. A line of the form `> {書類名}: {quote}` quotes a sentence of a document that the user confirmed. The question text is left out | main session |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode, schema 1.3 with `deep_dive` `null`. Specification `references/episode-format.md` | main session |

`{episode id}` is `e` plus three digits, the next free number in `episodes/`. A candidate id is `k` plus two digits, the next free number in `candidates.md`.

The inputs of Step 0 are pasted text, `.txt`, `.md` and `.docx` files. `scripts/docx_text.py` turns a `.docx` file into text. A `.pdf` file gets a reply that requests the Word file or the pasted text. The folder `career/` is personal information, read and written by the main session alone. The documents may state the current employer and the salary. They are stored as given. The procedure requests neither.

In the commands below, `{CAREER}` = `{DATA_ROOT}/career-private/career` and `{EP}` = `{DATA_ROOT}/career-private/episodes`.

## Before the first question

1. Read `references/episode-interview-rules.md`. It holds the rules both episode interviews share: the answers 覚えていない, あとで and 中断, the unit of the questions, the two probes and how an answer is stored.
2. Run the status script and read its output:

   ```bash
   python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json
   ```

   Leave `--map` out while `{CAREER}/map.json` is absent.
3. An episode the script lists under 聞き取り中 has an answers file and no record. Continue it first: see "Resuming" below.
4. Step 0 runs when `{CAREER}/map.json` is absent and when the user hands over a new document. Otherwise start at Step 1, or at Step 2 when `candidates.md` holds a candidate without a record and the request adds none.

## Step 0 Documents and the career map

| Step | What the main session does | Fixed wording |
|---|---|---|
| 0a Documents | One AskUserQuestion. A request that already hands over a document or says that none exists skips it | 書類を渡す／書類なしで始める |
| 0b Intake | With documents: one plain message asks for them. Each text is stored unchanged under `{CAREER}/sources/` as `resume.md` and `cv.md`. When the user hands over a new version of a document that `{CAREER}/sources/` already holds, the stored file is renamed to `{name}.{YYYYMMDD}.md` first (the date of the rename; a second rename on one day adds `-2`), the new text is stored as `{name}.md`, and the map is rebuilt from the current files `resume.md`, `cv.md` and `chronology.md`. A stored answers file keeps quotations of the earlier wording, and the earlier file lets `validate_episode.py` still find them. Without documents: one plain message asks for the chronology, stored as `chronology.md` | 履歴書と職務経歴書のファイルパスを教えてください。本文をそのまま貼り付けていただいても構いません。Word（.docx）、テキスト、Markdown 形式に対応しています。／これまでのお仕事を、時期と担当業務・案件ごとに、古い順に箇条書きで教えてください。 |
| 0c Map | Writes `{CAREER}/map.json` by `references/career-map-format.md`: one entry per job or project, every string a quotation. Takes periods from the 履歴書 where the 職務経歴書 lacks them. A rebuilt map keeps the `entry_id` of every row it already had, and a new row takes the next free number, so that the `career_entry` of each stored record keeps its row. Runs `validate_career_map.py`. Each WARN line goes into an entry or into `outside` | |
| 0d Check | Shows the map as a table (No., 時期, 所属・案件, 書類の記載, 記録済みのエピソード), lists under it by headline each stored record that has no `career_entry`, and asks in a plain message. Each addition and correction is appended to `chronology.md`. A line of a document that the user corrected goes into `outside`, and the entry quotes the correction from `chronology`. Then the map is rebuilt and validated | この一覧に載っていない仕事や、内容が異なる部分はありますか。なければ「なし」とお答えください。 |

No. is the number of the row: the row with the `entry_id` `c03` is 3.

```bash
python {SKILL_DIR}/scripts/docx_text.py {file}.docx --out {CAREER}/sources/{resume | cv}.md
python {SKILL_DIR}/scripts/validate_career_map.py {CAREER}/map.json --source {CAREER}/sources/{name}.md [--source {CAREER}/sources/{name}.md ...]
```

Pass `--source` for each of `resume.md`, `cv.md` and `chronology.md` that exists. The dated earlier versions are left out. The script reports an ERROR for a `--source` file that `sources` of the map does not list, so a map rebuilt after Step 0d lists `chronology`.

| Result of `validate_career_map.py` | Action |
|---|---|
| ERROR | Correct the map and run the script again. A quote the source lacks is rewritten word for word from the source |
| WARN on a line of a source | Put the line into an entry as a quote, or its number into `outside` when the line holds contact details, education, licences, 志望動機 or 本人希望. For a line of a document that the user corrected in Step 0d, put its number into `outside` and quote the correction from `chronology` in the entry. Then run the script again |
| WARN on an entry with `period` `null` | Go on. Step 4 asks for the period |
| PASS | Go on |

## Step 1 Candidates

The candidates are events of the user's work, one line each in the user's words. The list is collected in one message, and it grows whenever the user names another event.

1. Show the map as a table (No., 時期, 所属・案件, 記録済みのエピソード, 候補). The last two columns come from the status script.
2. Ask for the candidates in one plain message:

   ```text
   この一覧の仕事の中から、面接で話せそうな出来事を思いつくまま 1 行ずつ挙げてください。行の先頭には一覧の番号を付けてください。成果が出た仕事、失敗から学んだ仕事、最も難しかった仕事、転機になった仕事などを手がかりにすると探しやすくなります。順番は問いませんし、まずは一つだけでも構いません（あとから追加できます）。手帳や予定表、メールの履歴を見ながら進めていただいても大丈夫です。
   ```

3. Write each line to `{EP}/candidates.md` as one row, by `references/episode-format.md`. The number at the head of a line goes into the column 経歴 as the `entry_id` of that row, and the rest of the line goes into the column 出来事 unchanged. A line without a number gets `-` in the column 経歴. A map row for which the user names no event is left as it is, and no message asks for one.
4. A request that already names an event (「障害対応の自動化の件を整理したい」) skips the question. The event in the user's words is the one new candidate.
5. A request that names a theme and no event (「失敗談を整理したい」) gets the lead question of that theme in place of the question of item 2:

   | Theme | Lead question |
   |---|---|
   | `success` | この一覧の仕事の中から、最も成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `failure` | この一覧の仕事の中から、失敗から最も多くを学んだ出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `hardest` | この一覧の仕事の中から、最も難しかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |
   | `other` | この一覧の仕事の中から、{the user's theme} の仕事で最も成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。 |

6. When the user cannot name an event, send one recall aid and then the question again [jobcard]: 「その時期の 1 日の仕事の流れを、順に教えてください。」
7. The second set of cues goes out when the user asks for more candidates, and when the user chooses 候補を追加する in Step 6:

   ```text
   次の切り口で思い当たる出来事があれば、同じ形式で挙げてください。なければ「なし」とお答えください。
   1. 仕事の進め方や仕組みの課題に自ら気づき、改善した出来事
   2. 予期せぬトラブルや事態に対応した出来事
   3. 上司や関係部署を説得し、納得を得た出来事
   4. 顧客や社外の相手と利害を調整した出来事
   5. メンバーや後輩を育てた出来事
   ```

The sources behind the step:

- The candidates come after the map. The Life Story Interview takes the chapters of a life first and then the key scenes that stand out in them [lsi]. A chronology supplies recall cues that an abstract question lacks: events of the same period and the order of employers [belli-cal]. A calendar gave higher quality reports than a question list in 12 of 23 comparisons [psid-ehc], and most calendar instruments increase the completeness of the accounts [glasner-2009]. The MHLW Job Card guide goes from a chart to 3 episodes and then to the 職務経歴シート [jobcard].
- A candidate is what happened, in one line, with the number of its row. In a diary study of two adults over twenty years, the content of an event was the strongest first cue, and its date was the most effective second cue [catal-2004].
- The first set of cues names the themes that mid-career interviews in Japan ask for. They are the 成功談 and the 失敗談 [mynavi], and the work the candidate is proud of, the largest failure and the hardest work, each with its own intent [mynavi-48]. Published rating scales rate the difficulty an action met [opm, tldv]. The high point, the low point and the turning point are the first key scenes of the Life Story Interview [lsi].
- The second set of cues follows the portable skills that the MHLW publishes for the job changes of mid-career white-collar workers: 課題の設定, 状況への対応, 社内対応 and 上司対応, 社外対応 and 部下マネジメント [portable]. It is another route to the same memory, since a different cue recalls a different part of a complex event [ci-meta].
- The list takes any order and grows later. Guides to the キャリアの棚卸し tell the person to write down what comes to mind first and to add what is missing afterwards [rds-tanaoroshi], and to look at a 手帳, a schedule and mail while doing so [ragent-tanaoroshi].
- The list asks for as many events as come to mind. A candidate brings several episodes to one interview [kaonavi, amazon-lp], and recruiters ask for a variety of examples in place of one example for every question [amazon-examples].
- A row without a candidate stays empty. A person asked to fill a gap may stretch the neighbouring episodes to cover it [glasner-2009].
- One specific example is what recruiters ask for [amazon-tips, ku], and concrete cues help the recall of one event [memory]. Priming for the best case raised the consistency of answers to behaviour questions [bdi-priming]. The lead questions therefore ask for the top case and one event, with cues and time.

## Step 2 Choice

1. **The candidate.** One AskUserQuestion offers up to 3 candidates without a record and ほかの候補を表示する while more remain. Candidates of map rows with no stored episode come first. With one candidate there is no question: say which one is recorded and go on (`references/question-protocol.md`). Question: どの出来事から整理しますか？ A candidate the user says to drop keeps its row, with 見送り in the column エピソード, and no later question offers it.
2. **The map row.** A candidate with `-` in the column 経歴 gets one AskUserQuestion with up to 3 map rows and 一覧にない仕事. The answer goes into the column 経歴. 一覧にない仕事 keeps `-`, and the record then has `career_entry` `null`. Question: 「{出来事}」は、一覧のどの仕事の出来事ですか？
3. **The theme.** One AskUserQuestion with the three themes. A theme the request or the candidate's line states in words is taken as given, with no question. A theme the user writes through Other is recorded as `other`, and its wording goes into the answers file. With a criterion of a posting the theme is `requirement`, and the question is skipped. Question: この出来事は、次のどれに最も近いですか？ Options: 成功した仕事／失敗から学んだ仕事／最も難しかった仕事
4. Take the next free episode id. Write the candidate's line to `{EP}/{episode id}.answers.md` as its first paragraph. The line is the headline of the record.

## Step 3 Account

One plain message asks for the whole event. It carries the briefing, so no message precedes it:

```text
「{出来事}」を面接で話せる形に整理します。どんな状況で、ご自身が何をして、結果どうなったのかを、最初から最後まで順を追って教えてください。話し言葉や箇条書き、音声入力でも構いません。ご自身の行動は主語を「私は」にして書いてください。なお、覚えていない点は「覚えていない」、あとで答えたい場合は「あとで」、途中でやめるときは「中断」と入力してください。
```

`{出来事}` is the candidate's line. The account is appended to the answers file as the user wrote it, and no question interrupts it.

- The account comes whole. The cognitive interview takes a free account before its questions [ci-review, ci-meta], and the Behavioral Event Interview opens with the person's own outline of the event [bei]. The guidance for interviews of witnesses in England and Wales starts with a free narrative, forbids interrupting it, and then probes each topic that the account has not covered [abe].
- The briefing gives 「私は」 as the form to speak in and allows 覚えていない. The interview script of the Behavioral Event Interview gives the same instruction to the person interviewed [bei]. An instruction to report without guessing is a component of the cognitive interview [ci-meta]. The reasons for the purpose in the first sentence, for the voice input and for the three answers are in `references/episode-interview-rules.md`.

## Step 4 Open fields

Map the account to the fields of the frame, in the order of the table. A field is open when the account lacks a sentence for it. Each open field gets one question, and a field the account holds gets none.

| Field | Single question |
|---|---|
| `period`, `situation` | その出来事があった時期と、当時のチーム体制を教えてください。 |
| `role` | その中で、ご自身の担当領域と責任の範囲はどこまででしたか。 |
| `task` | 当時、達成すべき目標は何でしたか。 |
| `actions[].did` | そのときご自身が実際に取った行動を、起きた順に 3〜5 個挙げてください。 |
| `result` | その行動の結果、状況はどう変わりましたか。数値で表せる成果があれば、具体的な数字も教えてください。 |

1. `actions` takes one element for each action of the user that the account states, in the order of events. The `did` of an element is that action in the user's words. The question on `actions` goes out only when the account states no action of the user.
2. Before the first question, say how many follow: 「あと {n} 点だけ伺います。」 With no open field, go to Step 5.
3. For an open field, a statement of the chosen map row comes before the single question. See "Reminders and cue lines" below.
4. In the single form each question is one message. In the block form the open fields go out in one message as numbered lines (`references/episode-interview-rules.md`).
5. An answer of 覚えていない sets the field to `null` and adds it to `not_recalled`. An answer of あとで leaves the field `null` and outside `not_recalled`. Each field is asked once. A second answer that still lacks content for the field leaves it open.
6. A sentence of the account that states a reason, a difficulty, a lesson or what other people said fills its field of the record as well. Those fields are `reason`, `basis`, `obstacle` and `detail` of an action, `success_measure`, `constraints`, `lesson` and the angles. The deep dive then skips the question.

### Reminders and cue lines

`{書類名}` is 履歴書 for the source `resume`, 職務経歴書 for `cv` and 経歴の箇条書き for `chronology`. The `period` quote of the chosen row counts as a statement with the `field` `period`. An event outside the map has no row, and Step 4 then uses the single questions alone.

- **Reminder.** For each statement of the chosen row whose `field` is an open field, the reminder goes out in place of the single question. It reads 「{書類名}には「{quote}」と記載されています。この出来事についても同じ内容で合っていますか。異なる点があれば教えてください。」 A reply that leaves the field open is followed by the single question. The same holds for the other field of a single question that covers two fields, `period` and `situation`. The user's reply confirms the sentence, or corrects it. The confirmed sentence, or its confirmed part, is appended to the answers file as a quotation line `> {書類名}: {quote}`, before the reply. A rejected sentence stays out of the answers file. The field is then listed in `from_document`.
- **Cue line.** The single questions of `task` and `actions[].did` open with one cue line: 「{書類名}には「{quote}」と記載されています。」 The cue is the first statement of the chosen row that the cue table finds. The question after the cue line keeps its wording. A row with none of the listed statements gets the single question alone. In the block form, the cue precedes its question on the same numbered line, and the reminders are numbered lines among the questions.

The cue table. The cue is a sentence of the user's own document, and the answer stays the user's own.

| Question | Cue: the first statement of the chosen row with this `field`, in this order |
|---|---|
| `task` | `result`, `role` |
| `actions[].did` | `action`, `result`, `role` |

The sources behind the step:

- The frame follows the fields that the published guides give: the context and the user's own part [ci-meta, opm, amazon-guide], the action in the first person [bei, opm, kaonavi] and the result with figures [amazon-tips, opm, tldv]. Candidates' own stories run thin on action and result [storytelling]. The questions on `actions` and `result` therefore stay in the frame.
- A 職務経歴書 has no fixed form, and the キャリア式 has no single chronology [mynavi-career, mynavi-chrono]. Step 0c therefore takes periods from the 履歴書 where the 職務経歴書 lacks them, and Step 4 asks for a period the documents leave out.
- The map and the reminders hold verbatim quotations alone. A shown value draws false confirmation: 69.9% of 393 respondents left a false preload uncorrected, more often with complex histories [eggs-2015]. A script compares each quote with its source.
- The reminder names its source and asks whether the statement still holds, the wording that survey experiments found most accurate [jssam-2019]. A field with no statement keeps its open question, as reactive dependent interviewing does [jssam-2019, field-methods-2013].
- The cue line is quoted word for word, since supplied details and confirmatory feedback raise false reports [confab-2023, implant-2023]. The recall aid and the cue table keep the answer the user's own.
- LLM extraction fails mostly by leaving entries out and by merging two roles [npj-llm, resumebench]. A second LLM pass detects omissions at chance level, and a check that lists the source's facts and verifies each one recovers detection [omission]. `validate_career_map.py` therefore reports every figure and name of a document that the map leaves out, and Step 0d asks which work the map lacks.

## Step 5 Record

1. Write `{EP}/{episode id}.json` with the Write tool, by `references/episode-format.md`, as schema 1.3:
   - Each string takes its figures, Latin and katakana words and names from the answers file in the user's form.
   - `headline` is the candidate's line.
   - `career_entry` is the `entry_id` of the candidate's map row, or `null` for an event outside the map.
   - `from_document` lists the nullable fields whose value the user confirmed from a quoted sentence.
   - Every action holds `detail`, `reason`, `basis` and `obstacle`, each `null` unless item 6 of Step 4 filled it.
   - `angles` holds an element for each angle that item 6 of Step 4 filled, and is empty otherwise.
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

3. Show the record under the four STAR labels, with the mark （書類の記載を確認済み） after each field in `from_document`, and ask: 「修正が必要な点だけ教えてください。なければ「なし」とお答えください。」 A correction is appended to the answers file before the record changes. Then the script runs again. The script compares the record with the whole answers file, so a value the user has corrected still passes it. After a correction, show the changed fields again in the corrected wording.
4. Ask for the confidential items: 「ここまでの内容に、社外へ出せない企業名や金額、未公表の情報は含まれていますか。ある場合は、該当する言葉と伏せる際の言い換え表現を教えてください。なければ「なし」とお答えください。」 Each item goes into `confidential` with its `say_instead` wording. In the block form, items 3 and 4 are the two numbered lines of one message.
5. Write the episode id into the column エピソード of the candidate's row in `candidates.md`.

Acceptance alone cannot separate a correct value from approval without reading [unedited]. Step 5 therefore marks the fields that the user confirmed from a document. Recruiters warn against disclosing confidential matters of an employer [amazon-mistakes, crex].

## Step 6 Next

1. Run the status script again and show its table: the episodes with their stages, the candidates without a record and the count for each theme and each map row.
2. One AskUserQuestion. Question: 次は何をしますか？ Options:
   - 次の候補を整理する (offered while a candidate without a record remains; otherwise 候補を追加する, which sends the second set of cues of Step 1)
   - このエピソードを深掘りする (runs `references/procedure-episode-deep-dive.md` for the episode just recorded)
   - 終了する
3. The reply that closes the procedure gives:
   - the record
   - the `not_recalled` fields and the fields left open with あとで
   - the result line of `validate_episode.py`
   - the paths of the answers file and the record
   - the table of the status script

   It says that the deep dive and the notes for one posting can start in a new session. It gives requests such as 「{episode id} を深掘りして」 and 「{会社名} の面接に向けてエピソードを合わせて」 as examples.

## An episode for one criterion

Part 2 of `references/procedure-episodes.md` sends a criterion of a posting that no stored episode shows. The steps then run with these changes:

1. Step 1 shows the candidates without a record in one AskUserQuestion, up to 3, with the question 評価基準「{criterion}」に最も近い出来事はどれですか？ The candidates whose line names the work or the conduct of the criterion come first. Other takes an event the list lacks.
2. With no candidate without a record, the lead question goes out in a plain message: 「応募先の評価基準「{criterion}」に最も近い仕事の中から、一番成果が大きかった出来事を一つ選び、行の先頭に一覧の番号を付けて 1 行で挙げてください。案件や関わった相手、当時の時期などを手がかりに、ゆっくり思い出してみてください。」
3. The theme is `requirement`. Step 2 skips the theme question.
4. Step 6 returns to Part 2 in place of its question.

## Resuming

An answers file with no record beside it is an episode in progress. Read the answers file and `candidates.md`. The first paragraph is the candidate's line. When the file holds no account, send the message of Step 3. Otherwise map the paragraphs to the fields as Step 4 does and go on at the first open field. A paragraph that fits several fields, such as a lone 覚えていない, leaves all of them open, and those fields are asked again. The theme is asked again when no stored answer states it.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path career` and `--path episodes` print the two directories |
| `scripts/docx_text.py` | `{file.docx} --out {text file}`. Writes one line per paragraph or table row. Exit 0 success, 1 for a file that is no Word document |
| `scripts/validate_career_map.py` | `{map.json} --source {file} [--source {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--source {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL. The checks are listed in `references/episode-format.md` |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stage of every episode, the episodes in progress, the candidates without a record and the count for each theme and map row. Exit 0 listed, 2 unreadable directory |

## References

| File | Holds | Read at |
|---|---|---|
| `references/episode-interview-rules.md` | The rules both episode interviews share | Before the first question |
| `references/career-map-format.md` | The career map and the checks of `validate_career_map.py` | Step 0 |
| `references/episode-format.md` | The record, the answers file, the candidates file and the checks of `validate_episode.py` | Steps 1 and 5 |
| `references/procedure-episode-deep-dive.md` | The deep dive on a stored record | Step 6 |
| `references/procedure-episodes.md` | The criteria of one posting, which send a criterion here | An episode for one criterion |
| `references/pii-boundary.md` | That `career/` and `episodes/` stay in the main session | Every step |
| `references/question-protocol.md` | One question per AskUserQuestion call, and free text in plain messages | Every step |

## Sources

The rows from amazon-guide to opm were read on 2026-12-08 and 2026-12-10. The rows from eggs-2015 to resumebench were read on 2026-12-12. The rows from cdm to andreadis-2020 were read on 2026-12-13. A date is the one the page or the paper states.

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
