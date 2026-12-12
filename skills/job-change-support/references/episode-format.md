# episodes/{episode id}.json specification (episode-format)

The canonical specification of the episode record. A record holds one work episode of the user in STAR order, with four layers for each action and three other angles on the whole episode. The main session writes it at the end of an episode interview, and the episode procedure (`references/procedure-episodes.md`) reads it. `scripts/validate_episode.py` checks a record against this specification and against the answers the user gave. The same script checks a notes file against the record and the answers. This file also specifies the question table and the mock interview file of one posting, and `scripts/check_mock.py` checks the answers of a mock interview.

Location: `{DATA_ROOT}/career-private/episodes/{episode id}.json`, beside `{episode id}.answers.md`, which holds the user's answers unchanged. Both state the user's career, so they are personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

The record lies outside `references/field-catalog.md`, and `scripts/export_flat.py` keeps writing the four catalog types.

## Overall structure

```json
{
  "schema_version": "1.2",
  "episode_id": "e001",
  "recorded_at": "2026-12-09",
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
      "reason": "処理を続けたまま切り替えるため",
      "basis": "前回の移行で止まった工程の記録",
      "obstacle": "2 段階目でデータの件数が合わず、差分を毎晩照合した"
    },
    {"did": "段階ごとに検証の項目を決めた", "reason": null, "basis": null, "obstacle": null}
  ],
  "result": "6 月 20 日に移行を完了した",
  "lesson": "検証の項目を最初に決めると手戻りが減る",
  "angles": [
    {"angle": "others", "answer": "経理の担当者から、締め日に間に合ったと言われた"},
    {"angle": "alternatives", "answer": "一度に切り替える方法もあったが、止まると請求が遅れるので選ばなかった"},
    {"angle": "second_scene", "answer": null}
  ],
  "confidential": [{"item": "アクメ請求", "say_instead": "社内の請求システム"}],
  "not_recalled": ["success_measure"],
  "career_entry": "c01",
  "from_document": ["period", "result"]
}
```

## Fields

The fields below are required. The strings are Japanese in the user's wording.

| Field | Rule |
|---|---|
| `schema_version` | `"1.2"`. `"1.1"` lacks `career_entry` and `from_document`. `"1.0"` lacks these and `basis`, `obstacle` and `angles`. Both earlier versions stay known. Another value is WARN |
| `episode_id` | `e` plus three digits, equal to the file name without `.json` |
| `recorded_at` | A real date `YYYY-MM-DD` |
| `theme` | One of the themes below: what the lead question of the episode interview asked for |
| `headline` | Non-empty string: the user's one-line title |
| `period` | Non-empty string or `null`: when the event happened |
| `situation` | Non-empty string or `null`: SITUATION, the circumstances and the work |
| `role` | Non-empty string or `null`: the user's own position and responsibility |
| `task` | Non-empty string or `null`: TASK, the goal |
| `success_measure` | Non-empty string or `null`: how success was judged |
| `constraints` | Non-empty string or `null`: what made the work hard |
| `actions` | Array of one or more action elements: ACTION |
| `result` | Non-empty string or `null`: RESULT, with the figures the user gave |
| `lesson` | Non-empty string or `null`: what the user learned and what the user changes next time |
| `angles` | Array of two or three angle elements, each angle once. Required from schema 1.1 |
| `confidential` | Array of confidential elements. Empty when the user says nothing has to be withheld |
| `not_recalled` | Array of names of nullable fields, each name once. Each named field is `null` |
| `career_entry` | Version 1.2. `c` plus two digits, the `entry_id` of the row of the career map (`references/career-map-format.md`) the event belongs to, or `null` for an event outside the map |
| `from_document` | Version 1.2. Array of names of nullable fields, each name once: the fields whose value the user confirmed from a quoted sentence of a document. Each named field holds text |

A record of version 1.0 or 1.1 passes without `career_entry` and `from_document`. A record of version 1.2 holds both, besides every field version 1.1 requires.

The nullable fields:

- `period`
- `situation`
- `role`
- `task`
- `success_measure`
- `constraints`
- `result`
- `lesson`

A nullable field is `null` in two cases. In the first the user answered 覚えていない, and the field is listed in `not_recalled`. In the second the episode interview has yet to ask for it, and the validator reports it as WARN.

### Themes

| Theme | The lead question asked for |
|---|---|
| `success` | The work with the largest result |
| `failure` | The failure the user learned the most from |
| `hardest` | The hardest work |
| `requirement` | The work closest to one criterion of a posting |
| `other` | A theme the user wrote in their own words |

### An action element

The four fields are the four layers of the action, in the order the episode interview asks them.

| Field | Rule |
|---|---|
| `did` | Non-empty string: what the user did, said and thought in one scene |
| `reason` | Non-empty string or `null`: why the user chose that way |
| `basis` | Non-empty string or `null`: what the user looked at to decide. Required from schema 1.1 |
| `obstacle` | Non-empty string or `null`: what went worst while the user carried it out, and how the user dealt with it. Required from schema 1.1 |

A layer is `null` when the user answered 覚えていない or the answer added no fact.

### An angle element

| Field | Rule |
|---|---|
| `angle` | One of `others` (周囲の反応: what the people around actually said), `alternatives` (選ばなかった方法: the methods not chosen and why) and `second_scene` (別の場面: another work where the user used the same way) |
| `answer` | Non-empty string or `null`: the user's answer. `null` when the user answered 覚えていない or 該当なし |

### A confidential element

| Field | Rule |
|---|---|
| `item` | Non-empty string: a name, an amount or an unreleased matter the user withholds outside the company |
| `say_instead` | Non-empty string or `null`: the wording the user uses in its place |

## The answers file

`{episode id}.answers.md` holds the user's answers of one episode interview, one answer per paragraph in the order given. The wording, the figures and the symbols stay as the user wrote them. The question text is left out. A theme the user wrote through Other is the first paragraph. A correction and an item the user adds later, including a fact the user confirms after a mock interview, are appended as new paragraphs.

A line that holds a sentence of a document that a reminder displayed and the user confirmed is a quotation line:

```markdown
> 職務経歴書: 夜間の呼び出しを月 12 件から 3 件に削減
```

A quotation line is any line of the answers file that matches `> {履歴書 | 職務経歴書 | 経歴の箇条書き}: {quote}` after NFKC. It can stand alone, in a paragraph of quotation lines, or in a paragraph that also holds reply lines. The space after `>` can be missing. The name is that of the document the sentence comes from: 履歴書 for `resume`, 職務経歴書 for `cv` and 経歴の箇条書き for `chronology`. The user's reply follows as the next paragraph. A sentence the user rejected is left out, and a partly confirmed sentence is cut to the confirmed part. A line that opens with `>` and lacks this form is the user's own text, in every schema version. A quotation is part of the answers file, so its figures and names count as answers when the record and the notes are compared. Lines are counted by LF.

The answers file is the log of facts. The record is its index in STAR order. The record is complete and follows the order of events. The emphasis for one employer is chosen in the notes.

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
| `深掘り` | Optional, after the ones above | One item per action: the `did`, with the nested lines 理由, 判断の材料 and 困難と対処 |
| `別の観点` | Optional, after the ones above | One line per angle with an answer: 周囲の反応, 選ばなかった方法, 別の場面 |

In the five blocks from SITUATION to 学び, a line that does not start with `- ` belongs to the 本文, which is said in about 90 seconds, and a line that starts with `- ` is a detail line. The procedure gives the length of the 本文, and no script checks it.

The line that opens with `応募先の評価基準:` quotes the criterion in the wording of its source. The figures and words belong to the employer. The validator therefore leaves the first such line before the first heading out of the comparison with the answers. Any later line with the same opening is compared as a body line.

## The question table

`{DATA_ROOT}/career-private/talks/{posting id}/questions.md` holds the questions of the company's interviews for one posting, built in Part 4 of the episode procedure.

```markdown
# {company name} {job_title}（{posting id}） 面接の質問

研究の実行: companies/{slug}/research/{YYYYMMDD}/

| No. | 段階 | 質問 | 出典 | 確かめること | 評価基準 | エピソード |
|---|---|---|---|---|---|---|
| Q01 | 自己紹介 | 自己紹介をお願いします。 | 一般的な質問 | 第一印象、コミュニケーション能力、職務経験の概略、その経験が自社で生かせるか | 対応なし | |
| Q02 | 経験 | 障害対応で工夫したことを教えてください。 | 選考体験記 3 件（2024-05〜2026-02、一次・二次、インフラエンジニア）[E12, E15, E18] | 記載なし | 01 | e001 |

## 練習に使わない質問

| 質問 | 出典 | 理由 |
|---|---|---|
```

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
- `angles` holds fewer than two or more than three elements, or one angle twice
- `episode_id` differs from the file name without `.json`
- a field named in `not_recalled` holds text
- `schema_version` is `"1.2"` and `career_entry` or `from_document` is missing or breaks its rule
- a quotation line of the answers file holds a quote absent from every `--source` file
- the answers file holds a quotation line and no `--source` is given, or a `--source` file cannot be read
- (schema 1.2) `from_document` names a field and the answers file holds no quotation line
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

- `schema_version` is outside the known versions
- (schema 1.0) `angles`, or `basis` or `obstacle` of an action, is missing
- a nullable field is `null` and absent from `not_recalled`
- (with `--notes`) a word or a name comes from a target file alone
- (with `--notes`) one of the four required headings has no line under it

An item of `confidential` that consists of one figure is compared as the comparison with the answers reads figures. It matches a figure of the notes with the same value and counter. It also matches the same value when either side has no counter. Any other item is compared as text after NFKC. The comparison ignores these characters:

- case
- spaces and zero-width characters
- digit separators
- the emphasis marks `*`, `_`, `~` and the backtick

It also finds an item that a line break splits.

Each message on a line of the notes file gives the number of that line, counted by LF. A required heading that is missing has no line. Its message gives `--notes` in place of a line number. Each confidential item is reported once, at its first line.

## Check of the mock answers (check_mock.py)

```
python check_mock.py <mock.md> --answers <answers.md> [--answers <answers.md> ...] [--target <file> ...] [--json]
```

The script reads the lines of the mock file that start with `>`. It extracts the four kinds of items as `validate_episode.py` does and lists each item that every answers file lacks, with the number of its first line. An item that a target file holds is left out, because it is about the company. A `--target` ending in `.json` is read as the strings it holds.

Exit code 0 means no item is listed, 1 means one or more are listed, and 2 means a file cannot be read or the mock file holds no answer line.
