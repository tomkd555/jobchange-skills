# Interview preparation procedure

The layer above the four procedures that prepare the user for the interviews of a job change. It reads what the user has prepared so far, shows it in one table and sends the request to the procedure that prepares the next part. It asks no question of its own about the user's career, and it writes no file.

| Procedure | File | Prepares | Request |
|---|---|---|---|
| Episode organisation | `references/procedure-episode-organize.md` | The inventory of what the user did in each job, and the frame of one piece of work in STAR order | 「エピソードを整理したい」「経験の棚卸しをしたい」 |
| Episode deep dive | `references/procedure-episode-deep-dive.md` | The follow-up questions of an interviewer on a stored episode, in four rounds | 「障害対応の自動化の件を深掘りして」「深掘りの続きをしたい」 |
| Answer scripts | `references/procedure-interview-scripts.md` | The answer to one standard question as a spoken script, drafted from the user's documents, records and memo. The same procedure records a reading aloud, checks the story of the answers and prints the final checklist | 「自己紹介を台本にして」「転職理由の答えを作りたい」「定番の質問を準備したい」「テンプレ的な質問の対策をしたい」「一貫性を確かめたい」「最終チェックをしたい」 |
| Preparation for one posting | `references/procedure-episodes.md` | The criteria of one posting and the notes of the episodes chosen for them. It also prepares the questions of the company's interviews and a mock interview | 「{会社名}の面接に向けてエピソードを合わせて」「{会社名}の模擬面接をして」 |

Each of the four runs alone on its own request. This procedure runs when the request asks for interview preparation as a whole (「面接準備をしたい」「面接対策を始めたい」「面接まであと 1 週間ある」) and names none of the four.

## What an interview asks, and what prepares it

The stages are those of `references/interview-questions.md`, with the questions on terms added. The catalog `references/interview-question-templates.md` lists the questions of each stage.

| Stage | Questions | Prepared by | Material |
|---|---|---|---|
| 自己紹介 | The self-introduction | Answer scripts | The user's memo, the career map |
| 経歴 | The work history | Answer scripts | The user's memo, the career map |
| 転職理由と志望動機 | Why the user leaves, why this company, why this job | Answer scripts. The 志望動機 is written for one posting | The user's memo, the posting check, the research report |
| 経験 | Results, failures, the hardest work, strengths and weaknesses, conduct in one situation | Episode organisation and deep dive for the facts. Answer scripts for the spoken answer. Preparation for one posting for the notes of one criterion | The episode records and their answers files |
| 入社後 | What the user wants to do and become | Answer scripts, for one posting | The user's memo, the posting check, the research report |
| 条件 | The salary wished for, the starting date, other applications, transfers and overtime | Answer scripts | The user's memo |
| 逆質問 | The user's questions to the company | Answer scripts, for one posting | The user's memo, the points to confirm of the research report |
| 応募先に固有の質問 | The questions that the company's pages and interview reports state | Preparation for one posting (Part 4), then answer scripts for a row of the question table | `talks/{posting id}/questions.md` |

## Principles

1. **The user's words are the only source of the user's facts.** Every procedure below takes each period, figure, role, name, result, reason and wish from what the user wrote or said, or from a document the user handed over. A script checks each file against those words.
2. **The parts are of use alone.** Each procedure ends with stored files that the others read as they are. The user can prepare one answer on the morning of an interview, or every part over some weeks.
3. **The standard questions come first.** The guides name a small set of standard questions and advise preparing their answers, and a course for interviewers states that most applicants come with answers prepared for them (`references/interview-question-templates.md`, Where the questions come from). The table of this procedure therefore lists the core questions that have no script before anything else.
4. **No rating.** No reply of this procedure or of the four rates an answer, an episode or the user. A reply lists what a file holds and what it lacks, as facts.
5. **Everything runs in the main session.** No agent receives the memo, the answers, the records or the scripts (`references/pii-boundary.md`).

## Step 1 The state

In the commands below, `{CAREER}` = `{DATA_ROOT}/career-private/career`, `{EP}` = `{DATA_ROOT}/career-private/episodes`, `{TALKS}` = `{DATA_ROOT}/career-private/talks` and `{IV}` = `{DATA_ROOT}/career-private/interview`.

```bash
python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json
python {SKILL_DIR}/scripts/interview_status.py {IV}
python {SKILL_DIR}/scripts/interview_status.py {IV} --checklist {posting id} --talks {TALKS}
```

Leave `--map` out while `{CAREER}/map.json` is absent. List the folders under `{TALKS}`, and for each one whether `index.md`, `questions.md` and a file under `mock/` exist. Run the third command once for each posting that has a folder under `{IV}` or under `{TALKS}`.

Show the state in one table, built from the outputs and the listing alone:

| 準備 | 状態 |
|---|---|
| 書類と経歴の一覧 | {あり, with the number of rows of the map ／ なし} |
| エピソード | {n} 件（整理済み {n}、深掘り中 {n}）。未記録の候補 {n} 件 |
| 定番の質問の台本 | {n} 件。台本のない定番の質問: {the ids and the questions from 台本のない定番の質問（共通）} |
| 応募先ごとの準備 | {posting id}: 評価基準 {あり／なし}、質問の表 {あり／なし}、模擬面接 {n} 回、台本 {n} 件、最終チェックリストの残り {n} 件 |

A row with nothing to show says まだありません.

## Step 2 The next part

A request that states what to do goes to its procedure without a question. The routes:

| The request | Goes to |
|---|---|
| Names a standard question, or hands over a memo of what the user wants to say | Answer scripts |
| Asks for the standard questions as a whole | Answer scripts, section "Several questions" |
| Names an event of the user's work. Or hands over a 履歴書 or a 職務経歴書 or a memo about the work the user did | Episode organisation |
| Names a stored episode and asks for more depth | Episode deep dive |
| Names a posting or a company together with the criteria, the notes, the questions of its interviews or a mock interview | Preparation for one posting |
| Names a posting or a company together with a 志望動機, the 逆質問 or another answer | Answer scripts, with the posting as the scope |
| Reports the time of a reading aloud, or the points the user confirmed | Answer scripts, section Reading aloud |
| Wants to know whether 転職理由, 志望理由 and 将来ビジョン connect | Answer scripts, section The story of three answers |
| Requests a last check before an interview, or a list of what is still missing | Answer scripts, section The final checklist |

Otherwise ask one AskUserQuestion. Question: 面接準備のどこから始めますか？ Build the options from the state, by `references/question-protocol.md`, and leave out each option the state rules out:

| Option | Offered when |
|---|---|
| 定番の質問の回答を作る | A core question has no script |
| エピソードを整理する | Always |
| エピソードを深掘りする | A stored record has a round of the deep dive left |
| 応募先の面接に合わせる | A posting check or a company in `company_index.json` exists |
| 最終チェックリストを確認する | Both headings that start with 台本のない定番の質問 are absent from the output of `interview_status.py` |

With no stored file at all, the first option comes first and the question says so in its description: the answers to the questions that every interview asks need no other preparation.

## Step 3 After a procedure ends

Each of the four procedures ends with its own reply. The request may have come through this procedure. In that case add one line. It states the next part that the table of Step 1 shows as missing and the request that starts it. Example: 「自己紹介と転職理由の台本ができました。経験を尋ねる質問に向けて、「エピソードを整理したい」と伝えると次に進めます。」 The line states what is missing and proposes no order beyond the next part. It takes the place of the request that the reply of the procedure ends with. As a result, the reply holds one request (Principle 8 of `SKILL.md`).

## How the four procedures hand over to each other

| From | To | When |
|---|---|---|
| Answer scripts | Episode organisation | A template needs one event of the user's work and no stored episode fits |
| Answer scripts | Episode deep dive | The script of an episode answer needs the reason or the difficulty of an action, and the record has `deep_dive` `null` |
| Answer scripts | Posting check, company research | An answer for one posting needs the posting's terms or the company's own statements, and none is stored |
| Preparation for one posting | Episode organisation, episode deep dive | A criterion has no episode, or a chosen episode has no deep dive |
| Preparation for one posting (Part 4) | Answer scripts | The user wants a script for a row of the question table |
| Preparation for one posting (Part 5) | Answer scripts | After a mock interview the user wants to rewrite an answer |

The mock interview stays without the script: the user answers aloud from memory, and the review compares the answer with the records (`references/procedure-episodes.md`, Part 5).

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path career`, `--path episodes`, `--path talks` and `--path interview` print the four directories |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stage of every episode and the candidates without a record. With `--map` it prints the headline of each record beside its id in the list by map row |
| `scripts/interview_status.py` | `{interview directory} [--json]`. Lists the files and the reading aloud of every answer, and the core questions without a script. `--checklist {scope} [--talks {talks directory}]` prints the final checklist of one scope |

## References

| File | Holds | Read at |
|---|---|---|
| `references/procedure-episode-organize.md` | The episode organisation | Step 2 |
| `references/procedure-episode-deep-dive.md` | The episode deep dive | Step 2 |
| `references/procedure-interview-scripts.md` | The answer scripts, with the reading aloud, the story of the answers and the final checklist | Step 2 |
| `references/procedure-episodes.md` | The preparation for one posting: criteria, notes, question table and mock interview | Step 2 |
| `references/interview-question-templates.md` | The catalog of standard questions and their answer templates | The stage table |
| `references/interview-questions.md` | The stages of an interview and the questions every question table holds | The stage table |
| `references/interview-script-format.md` | The memo, the answer record, the script, the story file and the output of `interview_status.py` with its final checklist | Step 1 |
| `references/episode-format.md` | The episode record and the output of `episode_status.py` | Step 1 |
| `references/question-protocol.md` | One question per AskUserQuestion call and the check before asking | Step 2 |
| `references/pii-boundary.md` | That `career/`, `episodes/`, `talks/` and `interview/` stay in the main session | Every step |
