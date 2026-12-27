# Episode deep-dive procedure

Takes one stored episode record, which holds one piece of work, and asks the questions that an interviewer asks after the first answer. It runs as a second pass over an event that the organisation procedure (`references/procedure-episode-organize.md`) has recorded, at any later time. The questions come in four rounds. A round asks five questions at most, and the last round takes one action at a time with three questions at most. Each round ends with the record written and checked, and the user chooses after each round whether to go on. The parts of STAR keep the user's definitions:

```text
SITUATION（状況）：自身が置かれた状況や仕事内容を説明する。
TASK（タスク）：自身が達成しなければならなかった目標を説明する。
ACTION（アクション）：自身がどのような行動をとったのかを説明する。
RESULT（結果）：自身の行動の結果を説明する。
```

The procedure runs in the main session only, with no agent. No web tool therefore receives what the user says about their career. A script compares every figure and name of the record with the user's answers.

| Round | `rounds` | Label shown to the user | Asks | Questions |
|---|---|---|---|---|
| 1 | `focus` | 結果を左右した行動 | The action that decided the result, down four layers: the concrete steps, the reason, the basis and the difficulty | 4 at most |
| 2 | `result` | 結果の裏付け | How success was judged, the conditions behind the result, the user's own part in it and what other people said | 4 at most |
| 3 | `judgement` | 判断と学び | Who started the work, the constraints, the methods not chosen, the lesson and a second scene | 5 at most |
| 4 | `actions` | ほかの行動 | The reason, the basis and the difficulty of each other action, one action at a time | 3 at most for each action |

The rounds run in this order. A stored episode is ready for the notes of a posting after any round, and each further round adds material for follow-up questions.

## Principles

1. **The user's words are the only source of an episode's facts.** The record takes each figure, name and result from the answers file. A question states only the words that the user has already said, quoted from the record. A value inferred beyond those words is asked as a question.
2. **A second pass at a later time.** The deep dive goes over an event that the user has already told once. The Critical Decision Method takes the person's own account of one incident first, and then goes back over the same incident in three more sweeps. The third sweep goes back over each decision point for the cues, the basis of the assessment, the goals and the options [cdm]. A second interview brought back details that the first one lacked: a proportion of 0.21 of what witnesses recalled in it was new [odinot-2013]. The record of the first pass is shown before the questions, as the frame of the recall.
3. **The user checks what a round adds.** The details that came back only in a second interview were less accurate than the repeated ones, about 70% against 88% [odinot-2013]. Each round therefore ends with the added fields shown to the user, who corrects them before the next round. A script compares every figure and name with the answers.
4. **The decisive action first.** The user names the action that decided the result, and the four layers go to that action before any other. The user can stop after any round with the record complete up to that round, so the questions of the highest use come in the first rounds (`references/episode-interview-rules.md`).
5. **Each question once, and no pressing.** A question whose answer the stored answers already hold is skipped. An answer of 覚えていない closes the question. An answer that adds no fact closes it as well. Pressing for an answer invites a guess [ci-meta]. In a field experiment of structured interviews, follow-up probes went with more faking [faking]. A deep dive that piles question on question can feel like a 圧迫面接, and the person then says less [kaonavi-level].
6. **Questions that recall, not questions that argue.** The questions ask what the user did, saw, compared and heard. Guides for interviewers tell them to ask questions that make the person recall and not think [doda-competency]. The angle 周囲の反応 asks what the people around actually said, as the user heard it, and never what they thought [ci-meta].
7. **Scripts check the result.** `scripts/validate_episode.py` reports every figure and name of the record that the answers lack, and every question of a finished round that is still open. `scripts/episode_status.py` lists the rounds each episode has finished.
8. **No rating.** No reply of this procedure rates an episode or an answer. It gives no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer. The closing reply lists the questions left open, as facts of the record.
9. **The answers are stored as the user gave them.** A salary is never asked for. The user's own answers may state one, and the files under `episodes/` keep them unchanged. These files stay in the main session.
10. **A reply is short.** Every reply follows Principles 8 and 9 of `SKILL.md`. It holds a conclusion of three lines at most and one file path. It also holds either one block of three questions at most or one request. An episode is named by its content. The limit leaves out what the user checks. That is the record shown in Step 1 and the fields shown in Step 4.

## Data layout

Everything this procedure writes is under `{DATA_ROOT}/career-private/`.

| Path | Contents | Written by |
|---|---|---|
| `career-private/episodes/{episode id}.answers.md` | The user's answers, unchanged. The answers of the deep dive are appended after those of the organisation procedure, one answer per paragraph, in the order given. The question text is left out | main session |
| `career-private/episodes/{episode id}.json` | The STAR record of the episode, schema 1.3. This procedure fills the layers of the actions, `success_measure`, `constraints`, `lesson` and `angles`, and writes `deep_dive`. Specification `references/episode-format.md` | main session |
| `career-private/career/sources/` | The user's documents. Passed to the validator when the answers file holds a quotation line | read here |
| `career-private/episodes/candidates.md` | The inventory of the user's work. A piece of work that an answer names is appended as a new row | main session |
| `career-private/talks/{posting id}/index.md` | The criteria of one posting and the episode chosen for each | read here when the request names a posting |

In the commands below, `{CAREER}` = `{DATA_ROOT}/career-private/career`, `{EP}` = `{DATA_ROOT}/career-private/episodes` and `{TALK}` = `{DATA_ROOT}/career-private/talks/{posting id}`.

## The questions

Each question has fixed wording. `{行動}` is the `did` of the action in the user's words, and `{結果}` is `result` in the user's words. Key is the name the record and `not_recalled` use for the question.

### Round 1 結果を左右した行動 (`focus`)

The four layers of the action that the user chose in Step 2. Each layer asks about the answer of the layer before it.

| Key | Layer | Question |
|---|---|---|
| `actions[n].detail` | 具体的な進め方 | 「{行動}」について詳しく伺います。まず何から着手し、次にどう動きましたか。周囲に伝えた言葉があれば、そのときの言い回しのまま教えてください。 |
| `actions[n].reason` | 理由 | その方法を選んだ理由は何ですか。 |
| `actions[n].basis` | 判断の材料 | その方法に決める際、何を判断の材料にしましたか。 |
| `actions[n].obstacle` | 困難と対処 | 進める中で一番うまくいかなかったことは何ですか。また、どう対処したかも教えてください。 |

### Round 2 結果の裏付け (`result`)

| Key | Field | Question |
|---|---|---|
| `success_measure` | 達成の基準 | 目標を達成できたかどうかは、何をもって判断する決まりでしたか。 |
| `angles.premise` | 前の状態・期間・人数 | 結果の「{結果}」について、取り組む前の状態、かかった期間、関わった人数を教えてください。 |
| `angles.own_part` | 自分の貢献 | その結果のうち、ご自身の行動が直接つながった部分はどこですか。ほかのメンバーが担った部分とあわせて教えてください。 |
| `angles.others` | 周囲の反応 | その結果を受けて、上司や同僚、関係者からは実際にどんな言葉をかけられましたか。 |

When `result` is `null` and outside `not_recalled`, the question of `result` from the organisation procedure comes first: その行動の結果、状況はどう変わりましたか。数値で表せる成果があれば、具体的な数字も教えてください。 When `result` is `null` and in `not_recalled`, the question of `angles.premise` reads その結果 in place of 結果の「{結果}」.

### Round 3 判断と学び (`judgement`)

| Key | Field | Question |
|---|---|---|
| `angles.trigger` | きっかけ | 誰の発案で、何がきっかけとなって始まった取り組みですか。 |
| `constraints` | 制約 | その仕事を進める上で、ネックになっていた制約や障壁は何でしたか。 |
| `angles.alternatives` | 選ばなかった方法 | ほかに取り得た選択肢は何でしたか。また、それを選ばなかった理由も教えてください。 |
| `lesson` | 学び | この経験から学んだことと、今もう一度やり直すなら変えたい点を教えてください。 |
| `angles.second_scene` | 別の場面 | 同じやり方をほかの仕事にも応用した場面があれば、一つ教えてください。 |

### Round 4 ほかの行動 (`actions`)

For each action other than the one chosen in Step 2, in the record's order. The first question of an action opens with 「{行動}」について伺います。

| Key | Layer | Question |
|---|---|---|
| `actions[n].reason` | 理由 | その方法を選んだ理由は何ですか。 |
| `actions[n].basis` | 判断の材料 | その方法に決める際、何を判断の材料にしましたか。 |
| `actions[n].obstacle` | 困難と対処 | 進める中で一番うまくいかなかったことは何ですか。また、どう対処したかも教えてください。 |

- A record with one action has no round 4: the round joins `rounds` without a question.
- The round takes one action at a time. Steps 3 and 4 run once for each action, and the round joins `rounds` when no layer of another action is open.
- A record with four or more actions gets one AskUserQuestion before the round, as a multi-select question with the other actions as options, four to a question: 選んだ理由や苦労した点も残しておきたい行動はどれですか？ The layers of an action the user leaves out are closed without a question: their keys go into `not_recalled`.

### What the questions rest on

Interviewers say that a candidate's own account usually holds three things: the problem, the measure taken and the result. The interviewer then fills in the environment, the thinking and the trouble met [bizreach-sowa]. The organisation procedure records the first three. The rounds ask for the rest.

- **The four layers.** Interviewers dig into one episode with repeated questions to draw out the reasoning and the facts of an action [moneyforward, kaonavi-level]. A chain of such questions runs from the reason of a choice to the options compared [gaishishukatsu].
  - 具体的な進め方: the first thing done, and when, where, with whom and what [opm, kaonavi], in the order of time [doda-competency].
  - 理由: why the user chose that way [moneyforward, kaonavi, indeed-reason].
  - 判断の材料: the most important factor considered in taking the action [opm].
  - 困難と対処: the trouble met and how it was handled [kaonavi]. A person who cannot tell the trouble met may not have been at the centre of the work [bizreach-sowa], and the hardest point of a job is something only the person in charge can tell [bizreach-questions].
- **達成の基準 and 前の状態・期間・人数.** Recruiters ask how success was measured [amazon-3tips] and for the result in figures [amazon-tips, opm, tldv]. Interviewers make the conditions behind a result explicit, such as the resources, the period and the target, and compare them with their own company's [saponet-manual]. The environment changes the level of a result [bizreach-sowa].
- **自分の貢献.** An account of a result can hide that the leader or other members did the work, so interviewers ask for the role the person played [bi-morimoto]. A candidate's presentation leans toward appeal, and the split of roles and the degree of contribution are hard to see from it [saponet-50].
- **周囲の反応.** The competency interview asks what the people around said about the result [kaonavi-level, doda-competency]. Interviewers compare the candidate's view of themselves with the view of the people around them [hataractive].
- **きっかけ.** The scales of the competency interview separate an action done because someone said so from an action the person chose with a reason of their own [kaonavi, doda-competency]. Whether the person was told by a boss, copied someone or thought it out shows whether the result can be repeated [doda-facts].
- **選ばなかった方法.** A deep-dive compares the method used with the methods not chosen [jokatsu, gaishishukatsu]. The Critical Decision Method asks at each decision point for the options evaluated and chosen [cdm].
- **学び.** The guides ask what the person learned and would do differently [amazon-guide, opm, kaonavi].
- **別の場面.** The competency interview asks for a second scene to confirm that the behaviour recurs [kaonavi]. It weighs whether a result can be repeated above the size of the result [doda-competency].
- **What real interviews asked.** First-person reports of mid-career interviews hold the same follow-ups. One candidate was asked for the role in the work, for whether the building was done with the candidate's own hands, and for the hardest point of it. The writer adds that an answer which stops at the hardship carries no meaning [note-sier]. Another report holds the question of a past failure and how the candidate recovered from it [onecareer-amazon]. A guide by a former interviewer names two follow-ups on one experience: why the person did so, and whether another way was considered [baila].
- **The count of questions.** The count matters less than whether an answer adds new information [jokatsu]. Each angle is a recall cue of its own: a different cue recalls a different part of a complex event [ci-meta]. In a live interview, one theme takes 15 to 20 minutes to dig into [kaonavi].

## Steps

| Step | What the main session does | Fixed wording |
|---|---|---|
| 0 Episode | Identifies the record to deepen | See "Step 0" |
| 1 Record | Shows the stored record and sends the briefing | See "Step 1" |
| 2 The decisive action | One AskUserQuestion, before round 1 | この出来事の結果を最も左右した行動はどれですか？ |
| 3 Round | Asks the open questions of the next round | The tables above |
| 4 Record and choice | Writes and validates the record, shows what was added, and asks in one AskUserQuestion whether to go on | See "Step 4" |
| 5 Close | Asks for the confidential items of this session and closes | See "Step 5" |

Steps 3 and 4 repeat for each round, and in round 4 for each action.

### Step 0 Episode

1. Read `references/episode-interview-rules.md`.
2. Run the status script:

   ```bash
   python {SKILL_DIR}/scripts/episode_status.py {EP} --map {CAREER}/map.json
   ```

3. Take the episode the request names by its id or its headline. A request that names a posting takes the episodes that `{TALK}/index.md` gives for its criteria, the ones with the fewest finished rounds first.
4. Otherwise one AskUserQuestion offers up to 3 episodes. Each is shown by its headline. The ones with the fewest finished rounds come first. The question also offers ほかのエピソードを表示する while more remain. With one episode there is no question. Question: どのエピソードを深掘りしますか？
5. With no stored record, run `references/procedure-episode-organize.md` first. An episode the script lists under 聞き取り中 is finished there first.
6. A record that the script marks 仕事全体をまとめた記録 sums up a whole job, and a deep dive on it stays at the outline of the job. Turn it into the record of one piece of work first (`references/procedure-episode-organize.md`, A record of a whole job), and deepen that record.
7. A record of schema 1.0, 1.1 or 1.2 is rewritten as schema 1.3 before Step 1: see "Records of an earlier schema" below.

### Step 1 Record

Show the record under the four STAR labels, with its actions numbered, and the rounds already finished. Then send the briefing in the same message:

```text
ここまでの記録をもとに、面接官から深掘りされそうなポイントを伺います。質問は 4 つのパートに分かれており、1 パートあたり最大 5 問です。パートごとに記録を保存し、次に進むかどうかを選べます。覚えていない点は「覚えていない」、あとで答えたい場合は「あとで」、途中でやめるときは「中断」と入力してください。
```

### Step 2 The decisive action

One AskUserQuestion offers the actions of the record as options, each in the user's words. A record with one action has no question, and that action is the one chosen. A record with five or more actions offers the first three and ほかの行動を表示する. The index of the chosen action goes into `deep_dive.focus`. The question is asked once per episode. A later session keeps the stored `focus`.

### Step 3 Round

1. Take the next round that `deep_dive.rounds` lacks, in the order of the table. A round whose questions are all answered or listed in `not_recalled` is added to `rounds` without a question.
2. List the open questions of the round: each key whose value is `null` and which `not_recalled` lacks. A question whose answer the answers file already holds is skipped, and its field takes that answer.
3. Open the round with its label and the count of its open questions: 「{label}について、{n} 問伺います。」 In round 4 the opening names the action: 「「{行動}」について、{n} 問伺います。」
4. The questions of the round go out in the block form. They are numbered lines with three to a message at most. The user can ask for the single form at any time. In that form each question is one message (`references/episode-interview-rules.md`).
5. Append each answer to the answers file as the user wrote it. A piece of work that an answer names and that no row of `candidates.md` holds is appended there as a new candidate. The closing reply gives the count of such rows.
6. Close each question by the answer:

   | Answer | The field | `not_recalled` |
   |---|---|---|
   | Content for the question | The answer in the user's form | |
   | 覚えていない, or 該当なし for an angle | `null` | The key is added |
   | An answer that adds no fact to the stored answers | `null` | The key is added |
   | あとで | `null` | Not added. The question stays open, and the round stays out of `rounds` |
   | 中断 | `null` | Not added. Go to Step 4 with what has arrived, and then to Step 5 |

7. The two probes of `references/episode-interview-rules.md` apply, once per answer.

### Step 4 Record and choice

1. Update `{EP}/{episode id}.json` with the Write tool, by `references/episode-format.md`:
   - Each new string takes its figures, Latin and katakana words and names from the answers file in the user's form.
   - An angle with an answer is an element of `angles`. An angle answered 覚えていない or 該当なし has `answer` `null` or no element, and its key is in `not_recalled`.
   - `deep_dive.rounds` gains the round when none of its questions is open. `deep_dive.updated_at` is the date of the session.
2. Validate, with one `--source` for every `.md` file under `{CAREER}/sources/` when the answers file holds a quotation line:

   ```bash
   python {SKILL_DIR}/scripts/validate_episode.py {EP}/{episode id}.json --answers {EP}/{episode id}.answers.md [--source {CAREER}/sources/{name}.md ...]
   ```

   | Result | Action |
   |---|---|
   | ERROR on a field rule | Correct the record and run the script again |
   | ERROR on an item absent from the answers | Rewrite the string in the user's form and run the script again. When the record needs an item the answers lack, ask the user for it in a plain message, append the answer and run the script again |
   | WARN on a key of a round in `deep_dive.rounds` | The round is listed and one of its questions is open. Ask the question, or take the round out of `rounds` when the user answered あとで |
   | PASS | Go on |

3. Show the fields this round added, under their labels, in the wording of the record.
4. One AskUserQuestion. Question: 追加した内容に誤りがなければ、次の進め方を選んでください。修正したい点がある場合は「その他」にご記入ください。 Options:
   - 続ける（{label of the next round}、最大 {n} 問）
   - ここで終える

   Inside round 4, while an action with an open layer is left, the first option reads 次の行動へ進む（「{行動}」、最大 3 問）.

   
   A correction written through Other is appended to the answers file before the record changes. Then the script runs again, the changed fields are shown, and the question is asked again. After the last round there is no question: go to Step 5.

### Step 5 Close

1. Ask for the confidential items of this session in a plain message: 「今回の回答に、社外へ出せない企業名や金額、未公表の情報は含まれていますか。ある場合は、該当する言葉と伏せる際の言い換え表現を教えてください。なければ「なし」とお答えください。」 Each item is added to `confidential`, and the validator runs again. A session that added no answer skips the question.
2. Run the status script and read the row of the episode.
3. The closing reply gives three lines at most, one path and one request:
   - the headline of the episode, with the labels of the rounds finished and of the rounds left
   - the count of the questions without an answer. These are those in `not_recalled` and those left open with あとで. They are counted because they may come up in an interview. The count of the candidates that this session added stands on the same line
   - when a notes file under `talks/` was written from this episode: the company of that posting. The line also says that a new run of the notes takes in the added fields
   - the path of the record
   - the request that continues the work: 「{出来事}の深掘りを続けて」 while a round is left, otherwise 「{会社名} の面接に向けてエピソードを合わせて」. It can start a new session

   Show the fields added and the labels of the questions without an answer when the user asks for them. The same holds for the added candidates and the result of `validate_episode.py`.

## Records of an earlier schema

A record of schema 1.0, 1.1 or 1.2 holds the layers and the angles that one interview asked in a single sitting. Rewrite it as schema 1.3 before Step 1, without a question:

1. Add `detail` `null` to every action. Add `basis` and `obstacle` `null` to an action of schema 1.0 that lacks them.
2. Add `career_entry` `null` and `from_document` `[]` to a record that lacks them.
3. A record of schema 1.1 or 1.2 was asked every layer and the three angles. Add to `not_recalled` the key of each `reason`, `basis` and `obstacle` that is `null`, and the key of each of `angles.others`, `angles.alternatives` and `angles.second_scene` whose answer is `null`. Set `deep_dive` to `{"focus": null, "rounds": ["actions"], "updated_at": {today}}`.
4. A record of schema 1.0 was asked the `reason` of every action and none of `basis`, `obstacle` and the angles. Add to `not_recalled` the key of each `reason` that is `null`. Set `angles` to `[]` and `deep_dive` to `null`.
5. Set `schema_version` to `"1.3"` and validate the record.

For a record of schema 1.1 or 1.2 the rounds then ask only what the earlier interview left out: the decisive action and its `detail`, `angles.premise`, `angles.own_part` and `angles.trigger`.

## Scripts

| Script | Use |
|---|---|
| `scripts/jc_config.py` | `--path episodes`, `--path career` and `--path talks` print the directories |
| `scripts/episode_status.py` | `{episodes directory} [--map {map.json}] [--json]`. Lists the stage of every episode and the rounds left. With `--map` it prints the headline of each record beside its id in the list by map row. Exit 0 listed, 2 unreadable directory |
| `scripts/validate_episode.py` | `{record} --answers {answers} [--source {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL. The checks are listed in `references/episode-format.md` |

## References

| File | Holds | Read at |
|---|---|---|
| `references/episode-interview-rules.md` | The rules both episode interviews share | Step 0 |
| `references/episode-format.md` | The record, the answers file, `deep_dive`, the keys of `not_recalled` and the checks of `validate_episode.py` | Steps 3 and 4 |
| `references/procedure-episode-organize.md` | The organisation procedure, run first when no record exists | Step 0 |
| `references/procedure-episodes.md` | The notes for one posting, which read the record | Step 5 |
| `references/pii-boundary.md` | That `episodes/` stays in the main session | Every step |
| `references/question-protocol.md` | One question per AskUserQuestion call, and free text in plain messages | Every step |

## Sources

The rows from amazon-guide to opm were read on 2026-12-08 and 2026-12-10. The rows from cdm to bi-morimoto were read on 2026-12-13. The rows from note-sier to baila were read on 2026-12-14. Of the onecareer page, the part shown without a login was read. A date is the one the page or the paper states.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| amazon-guide | Amazon (About Amazon) | Amazon interview process: A step-by-step guide | 2025-04-08 | https://www.aboutamazon.com/news/workplace/amazon-interview-guide |
| amazon-tips | Amazon (About Amazon) | 11 Amazon interview tips from recruiters and hiring managers | 2024-02-06 | https://www.aboutamazon.com/news/workplace/recruiters-offer-their-best-tips-for-interviewing-at-amazon |
| amazon-3tips | Amazon (About Amazon) | An Amazon recruiting manager offers his 3 best tips for a successful job interview | 2024-01-26 | https://www.aboutamazon.com/news/workplace/amazon-interview-best-tips |
| ci-meta | Psychology, Public Policy, and Law | The Cognitive Interview: A meta-analytic review and study space analysis of the past 25 years | 2010 | https://repository.royalholloway.ac.uk/items/2f9938b0-c01b-7310-9ec8-e0aee92c9d17/9/Memon_Meissner_et_al_2010.pdf |
| tldv | tl;dv | tl;dr of Behavioral Interview Questions | undated page | https://tldv.io/blog/behavioral-interview-questions/ |
| kaonavi | カオナビ | コンピテンシー面接とは? 質問例と評価方法、手順、評価シート | 2026-08-13 | https://www.kaonavi.jp/dictionary/competency_mensetsu/ |
| kaonavi-level | カオナビ | コンピテンシー評価型面接とは? コンピテンシーレベル、質問例 | 2023-08-17 | https://www.kaonavi.jp/dictionary/competencyhyokagatamensetsu/ |
| moneyforward | マネーフォワード | コンピテンシー面接とは?導入メリットや質問手法を解説 | 2026-01-29 | https://biz.moneyforward.com/payroll/basic/112675/ |
| indeed-reason | Indeed Japan | ただ質問するだけではダメ? 面接で候補者の本質を見抜く2つのテクニック | undated page | https://jp.indeed.com/求人広告/c/info/two-techniques-for-identifying-a-candidates-true-nature-in-an-interview |
| gaishishukatsu | 外資就活ドットコム | 【就活の逆説 第18回】面接官の「なんで?」5連発は、圧迫ではなく救済だった | 2026-09-02 | https://gaishishukatsu.com/archives/8744f61c5a86434aadbec00fe59caccc |
| jokatsu | ジョーカツ | 【実際のESなど6件】自己分析 深掘りの質問と手順｜過去経験から強みを探す方法 | 2026-10-10 | https://jo-katsu.com/campus/303849/ |
| hataractive | ハタラクティブ | 面接で「周りからどう思われているか」と聞く意図や回答方法を解説 | 2025-02-07 | https://hataractive.jp/useful/1981 |
| faking | Purdue University | Essays on faking in the employment interview | 2005 | https://docs.lib.purdue.edu/dissertations/AAI3210738 |
| opm | U.S. Office of Personnel Management | Structured Interviews: A Practical Guide | 2008-09 | https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf |
| cdm | Proceedings of the Annual Meeting of the Cognitive Science Society 28 (Sieck, McHugh & Smith) | Use of Cognitive Field Research Methods to Investigate Cultural Groups: The Case of Individual Decision Making in Middle Eastern Crowds | 2006 | https://escholarship.org/content/qt0vx9s07v/qt0vx9s07v.pdf |
| odinot-2013 | PLoS ONE 8(10) (Odinot et al.) | Are Two Interviews Better Than One? Eyewitness Memory across Repeated Cognitive Interviews | 2013-10-03 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0076305 |
| doda-competency | doda人事ジャーナル (パーソルキャリア) | コンピテンシー面接とは？質問例と評価基準、やり方を解説【評価シート付】 | 2025-03-31 | https://www.dodadsj.com/content/220715_competency_interview/ |
| doda-facts | doda人事ジャーナル (パーソルキャリア) | 【面接質問付き】実績を盛られるのは当たり前!?「事実を見抜く面接官」になる方法 | 2021-10-28 | https://www.dodadsj.com/content/211028_attaxsales_sakai/ |
| bizreach-sowa | BizReach withHR (ビズリーチ) | 【イベントレポート】基礎から学ぶ面接官養成講座　ミスマッチを防ぐための見極めと評価（第4回／全6回） | 2024-12-12 | https://media.bizreach.biz/43374/ |
| bizreach-questions | BizReach withHR (ビズリーチ) | 中途採用面接において面接官が行うべき質問とは？ 注意点も紹介 | 2025-09-10 | https://media.bizreach.biz/14761/ |
| saponet-manual | マイナビ HUMAN CAPITAL サポネット | 面接官マニュアル｜中途採用面接での質問内容やポイントを徹底解説 | 2023-06-16 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_manual-testing-interview-questions_210611.html |
| saponet-50 | マイナビ HUMAN CAPITAL サポネット | 中途採用面接で聞くべき厳選質問集［50選］｜面接官の心得 | 2022-11-09 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_50-interview-questions_210611.html |
| bi-morimoto | Business Insider Japan | 採用面接でいい人材を見極められない…話を「盛る」応募者を判別できる質問の投げかけ方 | 2021-03-15 | https://www.businessinsider.jp/article/231062/ |
| note-sier | note (タマオ@ライフ雑記) | 【体験談】30代Sierの転職面接で聞かれたこと | 2025-08-18 | https://note.com/fine_macaw1840/n/n63a1f9325a17 |
| onecareer-amazon | ワンキャリア転職 | アマゾンジャパン(チームマネージャー)の選考体験談詳細_中途面接(1次面接)_No.11276 | 2026-03-11 | https://plus.onecareer.jp/companies/182/selection_reports/11276/interview/1 |
| baila | ＠BAILA | 【保存版】年収・キャリアUPで内定をつかむ転職面接ガイド | 2026-12-10 | https://baila.hpplus.jp/blogs/asahi_saori/85856 |
