# episodes/{episode id}.json specification (episode-format)

The canonical specification of the episode record. A record holds one work episode of the user in STAR order: one piece of work with a goal and a result of its own, inside a job or a project of the career map, with the layers of each action and the other angles on the whole episode. Two procedures write it in the main session. The organisation procedure (`references/procedure-episode-organize.md`) writes the frame of the episode, and the deep-dive procedure (`references/procedure-episode-deep-dive.md`) adds the layers and the angles round by round. The episode procedure (`references/procedure-episodes.md`) reads it. `scripts/validate_episode.py` checks a record against this specification and against the answers the user gave. The same script checks a notes file against the record and the answers. `scripts/episode_status.py` lists the stage of every record. This file also specifies the candidates file, the question table and the mock interview file of one posting, and `scripts/check_mock.py` checks the answers of a mock interview.

Location: `{DATA_ROOT}/career-private/episodes/{episode id}.json`, beside `{episode id}.answers.md`, which holds the user's answers unchanged. Both state the user's career, so they are personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

The record lies outside `references/field-catalog.md`, and `scripts/export_flat.py` keeps writing the four catalog types.

## Overall structure

```json
{
  "schema_version": "1.3",
  "episode_id": "e001",
  "recorded_at": "2026-12-13",
  "theme": "success",
  "headline": "請求システムの移行を 3 か月で完了",
  "period": "2025 年 4 月から 6 月",
  "situation": "5 名のチームで請求システムを運用していた",
  "role": "移行計画の担当",
  "task": "6 月末までに新しい基盤へ移行する",
  "success_measure": null,
  "constraints": "移行中も請求の処理を続ける必要があった",
  "actions": [
    {
      "did": "移行の手順を 4 段階に分けた",
      "detail": "最初に処理の一覧を作り、止められない処理を後の段階に回した",
      "reason": "処理を続けたまま切り替えるため",
      "basis": "前回の移行で止まった工程の記録",
      "obstacle": "2 段階目でデータの件数が合わず、差分を毎晩照合した"
    },
    {"did": "段階ごとに検証の項目を決めた", "detail": null, "reason": null, "basis": null, "obstacle": null}
  ],
  "result": "6 月 20 日に移行を完了した",
  "lesson": null,
  "angles": [
    {"angle": "premise", "answer": "前回の移行は 5 か月かかった。今回は 5 名で 3 か月だった"},
    {"angle": "own_part", "answer": "手順の分割と検証の項目は自分が決めた。切り替えの作業は 5 名で行った"},
    {"angle": "others", "answer": "経理の担当者から、締め日に間に合ったと言われた"}
  ],
  "confidential": [{"item": "サンプル請求", "say_instead": "社内の請求システム"}],
  "not_recalled": ["success_measure", "actions[0].reason"],
  "career_entry": "c01",
  "from_document": ["period", "result"],
  "deep_dive": {"focus": 0, "rounds": ["focus", "result"], "updated_at": "2026-12-13"}
}
```

`not_recalled` of this example is shortened: a record lists `actions[0].reason` only when that layer is `null`.

## Fields

The fields below are required. The strings are Japanese in the user's wording.

| Field | Rule |
|---|---|
| `schema_version` | `"1.3"`. The earlier versions `"1.0"`, `"1.1"` and `"1.2"` stay known: see "Earlier versions" below. Another string is WARN, and the record is checked by the rules of `"1.3"`. A value of another type is ERROR |
| `episode_id` | `e` plus three digits, equal to the file name without `.json` |
| `recorded_at` | A real date `YYYY-MM-DD`: the day the organisation procedure wrote the record |
| `theme` | One of the themes below |
| `headline` | Non-empty string: the line of the candidate, which names one piece of work. The label of a row of the career map is no headline |
| `period` | Non-empty string or `null`: when this piece of work happened. It is the user's account of it. Where the account gives none, it is the period quotation of the row of the career map |
| `situation` | Non-empty string or `null`: SITUATION, the setting the user was in: the job this piece of work belonged to and the team with its size |
| `role` | Non-empty string or `null`: the user's own position and responsibility in this piece of work |
| `task` | Non-empty string or `null`: TASK, the problem this piece of work had to solve and the goal the user had to reach, with its deadline and its target figure |
| `success_measure` | Non-empty string or `null`: how success was judged |
| `constraints` | Non-empty string or `null`: what made the work hard |
| `actions` | Array of one or more action elements: ACTION, the steps the user took on the problem and toward the goal |
| `result` | Non-empty string or `null`: RESULT, what changed through those actions, with the figures the user gave |
| `lesson` | Non-empty string or `null`: what the user learned and what the user changes next time |
| `angles` | Array of angle elements, each angle once at most. Empty before the deep dive |
| `confidential` | Array of confidential elements. Empty when the user says nothing has to be withheld |
| `not_recalled` | Array of keys, each once: the questions closed without an answer. See "Open and closed questions" below |
| `career_entry` | `c` plus two digits, the `entry_id` of the row of the career map (`references/career-map-format.md`) the event belongs to, or `null` for an event outside the map |
| `from_document` | Array of names of nullable fields, each name once. It lists the fields recorded from a sentence of a document or of the memo. The answers file holds each such sentence as a quotation line. Each named field holds text. A field that the user corrected in their own words is left out. `actions` has no name here |
| `deep_dive` | `null` before the deep dive, or the deep-dive element below |

The nullable fields:

- `period`
- `situation`
- `role`
- `task`
- `success_measure`
- `constraints`
- `result`
- `lesson`

The organisation procedure asks for the frame: `period`, `situation`, `role`, `task`, the `did` of each action and `result`. The deep-dive procedure asks for `success_measure`, `constraints`, `lesson`, the other layers of the actions and the angles.

### Open and closed questions

A value of `null` has one of two meanings, and `not_recalled` tells them apart.

| State | The value | `not_recalled` | Meaning |
|---|---|---|---|
| Closed without an answer | `null` | Holds the key | The user answered 覚えていない, or 該当なし for an angle, or the answer added no fact, or the user left the action out of the last round of the deep dive. The question is never asked again |
| Open | `null`, or an angle with no element | Lacks the key | The question has not been asked, or the user answered あとで. A later sitting asks it |

The keys of `not_recalled`:

| Key | Names |
|---|---|
| The name of a nullable field, such as `success_measure` | That field |
| `actions[n].detail`, `actions[n].reason`, `actions[n].basis`, `actions[n].obstacle` | That layer of the action with the index `n`. The index counts from 0, as the messages of the validator do |
| `angles.others`, `angles.alternatives`, `angles.second_scene`, `angles.premise`, `angles.own_part`, `angles.trigger` | That angle |

A key in `not_recalled` names a value that is `null`, or an angle with no element.

### Themes

| Theme | The episode is |
|---|---|
| `success` | The work with the largest result |
| `failure` | The failure the user learned the most from |
| `hardest` | The hardest work |
| `requirement` | The work closest to one criterion of a posting |
| `other` | A theme the user wrote in their own words |
| `work` | A piece of work from the inventory of a job, recorded without a theme |

The theme is `work` unless the request or the lead question of the organisation procedure states another. No question asks for it.

### An action element

The five fields are the layers of the action, in the order the questions go.

| Field | Rule |
|---|---|
| `did` | Non-empty string: what the user did in one scene. Asked by the organisation procedure |
| `detail` | Non-empty string or `null`: the concrete steps in the order of time, and the words the user said. Asked for the decisive action |
| `reason` | Non-empty string or `null`: why the user chose that way |
| `basis` | Non-empty string or `null`: what the user looked at to decide |
| `obstacle` | Non-empty string or `null`: what went worst while the user carried it out, and how the user dealt with it |

### An angle element

| Field | Rule |
|---|---|
| `angle` | One of the angles below |
| `answer` | Non-empty string or `null`: the user's answer |

| `angle` | Label | Holds |
|---|---|---|
| `premise` | 前の状態・期間・人数 | The state before the action, the period it took and the number of people involved |
| `own_part` | 自分の貢献 | The part of the result that came from the user's own action, and the part other people carried |
| `others` | 周囲の反応 | What the people around actually said |
| `trigger` | きっかけ | Who proposed the work and what set it off |
| `alternatives` | 選ばなかった方法 | The methods not chosen and why |
| `second_scene` | 別の場面 | Another work where the user used the same way |

An angle that has not been asked has no element, or an element with `answer` `null`.

### The deep-dive element

| Field | Rule |
|---|---|
| `focus` | The index of the decisive action in `actions`, counted from 0, or `null` while the user has not chosen it |
| `rounds` | Array of the rounds finished, each once, from `focus`, `result`, `judgement` and `actions` |
| `updated_at` | A real date `YYYY-MM-DD`: the day of the last deep-dive sitting |

A round is finished when none of its questions is open. `focus` holds an index when `rounds` holds `focus`.

| Round | Its questions |
|---|---|
| `focus` | `detail`, `reason`, `basis` and `obstacle` of the action that `focus` names |
| `result` | `success_measure`, `angles.premise`, `angles.own_part`, `angles.others` |
| `judgement` | `angles.trigger`, `constraints`, `angles.alternatives`, `lesson`, `angles.second_scene` |
| `actions` | `reason`, `basis` and `obstacle` of every other action. Every action while `focus` is `null` |

### Earlier versions

| Version | Differs from 1.3 |
|---|---|
| `"1.2"` | One interview asked the frame, the layers and the angles in a single sitting. It lacks `deep_dive` and `detail`. `angles` holds two or three elements from `others`, `alternatives` and `second_scene`. `not_recalled` holds names of nullable fields alone, and a layer or an angle that is `null` was answered 覚えていない |
| `"1.1"` | As 1.2, and it lacks `career_entry` and `from_document` |
| `"1.0"` | As 1.1, and it lacks `basis`, `obstacle` and `angles` |

A record of an earlier version passes the validator as it is. The deep-dive procedure rewrites it as 1.3 before it asks a question (`references/procedure-episode-deep-dive.md`, Records of an earlier schema).

### A confidential element

| Field | Rule |
|---|---|
| `item` | Non-empty string: a name, an amount or an unreleased matter the user withholds outside the company |
| `say_instead` | Non-empty string or `null`: the wording the user uses in its place |

## The answers file

`{episode id}.answers.md` holds the user's answers for one episode, one answer per paragraph in the order given: the line of the candidate, the account and the answers of the organisation procedure, and then the answers of each deep-dive sitting. The wording, the figures and the symbols stay as the user wrote them. The question text is left out, and so is a choice made in an AskUserQuestion. A theme the user wrote through Other is stored as a paragraph. A correction and an item the user adds later, including a fact the user confirms after a mock interview, are appended as new paragraphs.

A line that holds a sentence of a document or of the memo is a quotation line. It is one of these:

- the line of a candidate that the inventory took from a document or from the memo
- the period quotation of the map row, which fills `period`
- a sentence that a cue line displayed and the user confirmed

```markdown
> 職務経歴書: 夜間の呼び出しを月 12 件から 3 件に削減
```

A quotation line is any line of the answers file that matches `> {履歴書 | 職務経歴書 | 経歴の箇条書き | メモ}: {quote}` after NFKC. It can be a paragraph by itself. It can also sit in a paragraph of quotation lines or in one that also holds reply lines. The space after `>` can be missing. The name is that of the document the sentence comes from. The names are 履歴書 for `resume` and 職務経歴書 for `cv`. They are 経歴の箇条書き for `chronology` and メモ for `memo`. After a cue line, the user's reply follows as the next paragraph. A cue sentence the user rejected is left out. A partly confirmed one is cut to the confirmed part. A correction of a value recorded without a question is a later paragraph. The quotation line stays. A line that opens with `>` and lacks this form is the user's own text. This holds in every schema version. Quotations are part of the answers file. Their figures and names therefore count as answers in the comparison of the record and the notes. Lines are counted by LF.

The answers file is the log of facts. The record is its index in STAR order. The record is complete and follows the order of events. The emphasis for one employer is chosen in the notes.

## The candidates file

`{DATA_ROOT}/career-private/episodes/candidates.md` holds the inventory of the user's work, built in Step 1 of the organisation procedure: one row for each piece of work the user did in a job, and for each event the user named.

```markdown
# エピソードの候補

| No. | 経歴 | 出典 | やったこと | エピソード |
|---|---|---|---|---|
| k01 | c01 | 職務経歴書 | 夜間の呼び出しを月 12 件から 3 件に削減 | |
| k02 | c01 | 本人 | 監視の通知を止めたまま作業し、障害の発見が 40 分遅れた | e003 |
| k03 | - | 本人 | 新人 2 名の教育を担当し、3 か月で夜間の当番に入れるようにした | |
```

| Column | Content |
|---|---|
| No. | `k` plus two or more digits, the next free number. A row keeps its number |
| 経歴 | The `entry_id` of the map row the work belongs to, or `-` |
| 出典 | 本人 for a line the user wrote in a reply. メモ for a line of the standing memo, which counts among the user's own lines. 履歴書, 職務経歴書 or 経歴の箇条書き for a sentence that the inventory took from that document |
| やったこと | The line, unchanged. This is the user's own line or the line of the memo without its list mark. For a document, it is the sentence word for word. A `|` in the line is written `\|` |
| エピソード | The id of the episode recorded from the candidate, or empty, or 見送り |

The file gets each new candidate as a new row. Rows are never deleted. When the user drops a candidate, its row stays with 見送り in the column エピソード. `scripts/episode_status.py` reads the file. It lists the candidates without a record and counts the rows of each job. A job with no row of 本人 or メモ has had no inventory yet.

A file of plugin version 2.7.0 has four columns, without 出典, under the heading 出来事 in place of やったこと. The script reads each of its rows as a row of 本人. A row added to such a file takes the five columns, after the heading and the earlier rows are rewritten with 本人.

## The notes file

`{DATA_ROOT}/career-private/talks/{posting id}/{NN}-{episode id}.md` holds the lines of one episode for one criterion of one posting. `{NN}` is the two-digit row number of the criterion in `talks/{posting id}/index.md`.

```markdown
# {headline}

応募先の評価基準: {criterion}（{source}）

## SITUATION（状況）
## TASK（タスク）
## ACTION（アクション）
## RESULT（結果）
## 学び
## 深掘り
## 別の観点
```

The first non-empty line is the title in the form `# {headline}`. In the title, each `confidential` item of the headline gives way to its `say_instead` wording or is left out. The fixed `## ` headings, in order:

| Heading | Required | Holds |
|---|---|---|
| `SITUATION（状況）` | Required | 本文 and detail lines |
| `TASK（タスク）` | Required | 本文 and detail lines |
| `ACTION（アクション）` | Required | 本文 and detail lines |
| `RESULT（結果）` | Required | 本文 and detail lines |
| `学び` | Optional, after the four | 本文 and detail lines |
| `深掘り` | Optional, after the ones above | One item per action that has a layer with text: the `did`, with the nested lines 具体的な進め方, 理由, 判断の材料 and 困難と対処 |
| `別の観点` | Optional, after the ones above | One line per angle with an answer: きっかけ, 前の状態・期間・人数, 自分の貢献, 周囲の反応, 選ばなかった方法, 別の場面 |

In the five blocks from SITUATION to 学び, a line that does not start with `- ` belongs to the 本文, which is said in about 90 seconds, and a line that starts with `- ` is a detail line. The procedure gives the length of the 本文, and no script checks it.

The line that opens with `応募先の評価基準:` quotes the criterion in the wording of its source. The figures and words belong to the employer. The validator therefore leaves the first such line before the first heading out of the comparison with the answers. Any later line with the same opening is compared as a body line.

## The question table

`{DATA_ROOT}/career-private/talks/{posting id}/questions.md` holds the questions of the company's interviews for one posting, built in Part 4 of the episode procedure.

```markdown
# {company name} {job_title}（{posting id}） 面接の質問

研究の実行: {companies/{slug}/research/{YYYYMMDD}/ | なし}

| No. | 段階 | 質問 | 出典 | 確かめること | 評価基準 | エピソード |
|---|---|---|---|---|---|---|
| Q01 | 自己紹介 | 自己紹介をお願いします。 | 一般的な質問 | 第一印象、コミュニケーション能力、職務経験の概略、その経験が自社で生かせるか | 対応なし | |
| Q02 | 経験 | 障害対応で工夫したことを教えてください。 | 選考体験記 3 件（2024-05〜2026-02、一次・二次、インフラエンジニア）[E12, E15, E18] | 記載なし | 01 | e001 |

## 練習に使わない質問

| 質問 | 出典 | 理由 |
|---|---|---|
```

研究の実行 is なし when the table rests on the general questions alone and no research run was read.

| Column | Content |
|---|---|
| No. | `Q` plus two digits, in the order of the rows |
| 段階 | One stage of `references/interview-questions.md` |
| 質問 | The question in the wording of its source |
| 出典 | 企業の採用ページ with the evidence ids; 選考体験記 with the number of reports, the range of their dates, the stages, the jobs and the evidence ids; 一般的な質問; or 評価基準. A row with two sources names both |
| 確かめること | What the source states the question confirms, or 記載なし |
| 評価基準 | The row numbers of `index.md`, or 対応なし |
| エピソード | The episode ids that `index.md` gives for those criteria, or 0 件 |

## The mock interview file

`{DATA_ROOT}/career-private/talks/{posting id}/mock/{YYYYMMDD}-{n}.md` holds one mock interview, built in Part 5 of the episode procedure.

```markdown
# 模擬面接 {company name} {job_title}（{posting id}） {YYYY-MM-DD}

## Q02 {question}

出典: {source} / 評価基準: {numbers} / エピソード: {episode id}

面接官: {question}
> {the user's answer, as given}

面接官: {follow-up question}
> {the user's answer, as given}

## ふり返り

### 記録の回答にない項目
### 触れなかった行動
### 触れなかった部分
### 「私たち」と一般論
### 質問の出典と確かめること
```

Every line of the user's answers starts with `>`, and no other line does. A line of the interviewer starts with `面接官:`. The review holds no score, no grade, no judgement of good or bad, no prediction of the outcome and no model answer.

## Validation (validate_episode.py)

```
python validate_episode.py <episode.json> --answers <answers.md> [--notes <notes.md> [--target <file> ...]] [--source <file> ...] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL.

The script compares four kinds of items with the answers: figures, words in Latin letters, katakana words and names. It reads them as `scripts/validate_document.py` does, and the section Validation of `references/procedure-documents.md` defines each kind. Kanji and hiragana wording, the order of the sentences and the 文体 are free. The record and the notes can therefore turn spoken answers into written sentences.

`--source` is repeatable. Each file is a document of `{DATA_ROOT}/career-private/career/sources/`. The script looks for each quotation of the answers file in these files, after NFKC and with spaces, line breaks and zero-width characters ignored. A quotation must occur in one file as a whole, at an occurrence whose ends do not cut a number: it does not start with a digit that follows a digit, `.` or `,` in the file, and it does not end with a digit that a digit, or `.` or `,` and a digit, follows. One clean occurrence is enough.

`--target` is optional and repeatable, and it belongs to `--notes`. A file ending in `.json` is read as the strings it holds. Any other file is read as text. With no `--target`, the notes are compared with the answers alone.

ERROR:

- the record fails to parse as JSON, or the root is a value other than an object
- a field is missing or breaks its rule in the tables above
- (schema 1.1 and later) `angles`, or `basis` or `obstacle` of an action, is missing
- (schema 1.3) `detail` of an action is missing
- (schema 1.3) `angles` holds an angle outside the six, or one angle twice
- (schema 1.1 and 1.2) `angles` holds fewer than two or more than three elements, an angle outside `others`, `alternatives` and `second_scene`, or one angle twice
- `episode_id` differs from the file name without `.json`
- a field named in `not_recalled` holds text
- (schema 1.3) a key of `not_recalled` has a form outside the table of keys, names an action the record lacks, or names a layer or an angle that holds text
- (schema 1.3) `deep_dive` is missing, or is a value other than an object or `null`
- (schema 1.3) `focus`, `rounds` or `updated_at` of `deep_dive` is missing or breaks its rule: `focus` names no action, `rounds` holds a name outside the four or one name twice, or `updated_at` is no real date
- (schema 1.3) `rounds` holds `focus` and `focus` is `null`
- (schema 1.2 and 1.3) `career_entry` or `from_document` is missing or breaks its rule
- a quotation line of the answers file holds a quote absent from every `--source` file
- the answers file holds a quotation line and no `--source` is given, or a `--source` file cannot be read
- (schema 1.2 and 1.3) `from_document` names a field and the answers file holds no quotation line
- the answers file is empty or cannot be read
- a string of the record holds a figure or a Latin word or a katakana word or a name that the answers lack (the message gives the field path)
- `--target` is given without `--notes`, or a `--target` file cannot be read
- (with `--notes`) the first non-empty line lacks the `# ` title form
- (with `--notes`) a `## ` heading lies outside the fixed set, with or without spaces before it
- (with `--notes`) one of the four required headings is missing, or a heading is out of the fixed order
- (with `--notes`) a figure in the title or a body line is absent from the answers
- (with `--notes`) a word or a name in the title or a body line is absent from the answers and from every target
- (with `--notes`) a line outside the fixed headings holds an `item` of `confidential`

WARN:

- `schema_version` is a string outside the known versions. The record is checked by the rules of the newest version, 1.3
- (schema 1.0) `angles`, or `basis` or `obstacle` of an action, is missing
- (schema 1.0 to 1.2) a nullable field is `null` and absent from `not_recalled`
- (schema 1.3) `period`, `situation`, `role`, `task` or `result` is `null` and absent from `not_recalled`
- (schema 1.3) a question of a round that `deep_dive.rounds` holds is open: a field, a layer or an angle of the round is `null` and absent from `not_recalled`. A question of a round outside `rounds` gives no message
- (with `--notes`) a word or a name comes from a target file alone
- (with `--notes`) one of the four required headings has no line under it

An item of `confidential` that consists of one figure is compared as the comparison with the answers reads figures. It matches a figure of the notes with the same value and counter. It also matches the same value when either side has no counter. Any other item is compared as text after NFKC. The comparison ignores these characters:

- case
- spaces and zero-width characters
- digit separators
- the emphasis marks `*`, `_`, `~` and the backtick

It also finds an item that a line break splits.

An item that begins or ends with an ASCII letter or digit is found only where it is a whole word. The script judges this on the line before the spaces are removed. The item `AI` is found in 「AI を導入」 and in 「AIツール」, and stays unfound in `main`.

Each message on a line of the notes file gives the number of that line, counted by LF. A required heading that is missing has no line. Its message gives `--notes` in place of a line number. Each confidential item is reported once, at its first line.

## List of the episodes (episode_status.py)

```
python episode_status.py <episodes directory> [--map <career/map.json>] [--json]
```

Exit code 0 means that the list was printed. A directory that does not exist gives an empty list. Exit code 2 means that the directory cannot be read.

The script reads every `e###.json`, every `e###.answers.md` and `candidates.md` of the directory. It prints what the files hold and rates nothing.

| Block of the output | Holds |
|---|---|
| The table | One row per record: the id, the headline, the theme, the map row, the stage and what a later sitting asks |
| 聞き取り中 | The ids with an answers file and no record |
| 未記録の候補 | The rows of `candidates.md` with an empty column エピソード. A row taken from a document carries the name of the document |
| 読み取れなかった項目 | A row of `candidates.md` outside its form and a record that fails to parse, each with its file. A value of a record or of the map that has the wrong type. A `theme` or a `schema_version` outside its values. A candidate whose episode has neither a record nor an answers file |
| テーマ別の件数 | The count of records for each theme |
| 経歴一覧の行別 | With `--map`, this is a list by row of the career map. Each row shows the count of its rows in `candidates.md` and the count of those the user wrote (本人 and メモ). It shows the mark 洗い出し前 when the user wrote none. It also shows the records and the open candidates. The headline of each record stands beside its id. In the `--json` output, `episode_headlines` of a `career_entries` element maps a record id to its headline. A record with no readable headline maps to `null` |

With `--map`, the column 次に伺うこと opens with 仕事全体をまとめた記録 for two kinds of record, with the reason in brackets:

| Reason | The record |
|---|---|
| 見出しが仕事の名前と同じ | Its headline is the label of its map row |
| 行動に書類の文が n 件ある | Two or more of its actions have a `did` that is the quote of a statement of its map row. The actions of the record of one piece of work take one sentence of a document or of the memo at most. That sentence is the candidate's own |

Both comparisons run after NFKC and ignore spaces. Such a record sums up a whole job, and the organisation procedure turns it into the record of one piece of work (`references/procedure-episode-organize.md`, A record of a whole job).

The stage of a record:

| Stage | The record |
|---|---|
| 整理済み | Schema 1.3 with `deep_dive` `null` |
| 深掘り n/4 | Schema 1.3 with a deep-dive element that holds `n` rounds. The column 次に伺うこと names the rounds left |
| 整理・深掘り済み（旧形式） | An earlier schema. The column 次に伺うこと names the items the deep dive can add |

## Check of the mock answers (check_mock.py)

```
python check_mock.py <mock.md> --answers <answers.md> [--answers <answers.md> ...] [--target <file> ...] [--json]
```

The script reads the lines of the mock file that start with `>`. It extracts the four kinds of items as `validate_episode.py` does and lists each item that every answers file lacks, with the number of its first line. An item that a target file holds is left out, because it is about the company. A `--target` ending in `.json` is read as the strings it holds.

Exit code 0 means no item is listed, 1 means one or more are listed, and 2 means a file cannot be read or the mock file holds no answer line.
