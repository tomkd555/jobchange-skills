# episodes/{episode id}.json specification (episode-format)

The canonical specification of the episode record. A record holds one work episode of the user in STAR order. The main session writes it at the end of an episode interview, and the episode procedure (`references/procedure-episodes.md`) reads it. `scripts/validate_episode.py` checks a record against this specification and against the answers the user gave. The same script checks a notes file against the record and the answers.

Location: `{DATA_ROOT}/career-private/episodes/{episode id}.json`, beside `{episode id}.answers.md`, which holds the user's answers unchanged. Both state the user's career, so they are personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

The record lies outside `references/field-catalog.md`, and `scripts/export_flat.py` keeps writing the four catalog types.

## Overall structure

```json
{
  "schema_version": "1.0",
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
    {"did": "移行の手順を 4 段階に分けた", "reason": "処理を続けたまま切り替えるため"},
    {"did": "段階ごとに検証の項目を決めた", "reason": null}
  ],
  "result": "6 月 20 日に移行を完了した",
  "lesson": "検証の項目を最初に決めると手戻りが減る",
  "confidential": [{"item": "アクメ請求", "say_instead": "社内の請求システム"}],
  "not_recalled": ["success_measure"]
}
```

## Fields

The fields below are required. The strings are Japanese in the user's wording.

| Field | Rule |
|---|---|
| `schema_version` | `"1.0"`. Another value is WARN |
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
| `confidential` | Array of confidential elements. Empty when the user says nothing has to be withheld |
| `not_recalled` | Array of names of nullable fields, each name once. Each named field is `null` |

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

| Field | Rule |
|---|---|
| `did` | Non-empty string: what the user did, said and thought in one scene |
| `reason` | Non-empty string or `null`: why the user chose that way |

### A confidential element

| Field | Rule |
|---|---|
| `item` | Non-empty string: a name, an amount or an unreleased matter the user withholds outside the company |
| `say_instead` | Non-empty string or `null`: the wording the user uses in its place |

## The answers file

`{episode id}.answers.md` holds the user's answers of one episode interview, one answer per paragraph in the order given. The wording, the figures and the symbols stay as the user wrote them. The question text is left out. A theme the user wrote through Other is the first paragraph. A correction and an item the user adds later are appended as new paragraphs.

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
```

The first non-empty line is the title in the form `# {headline}`. In the title, each `confidential` item of the headline gives way to its `say_instead` wording or is left out. The fixed `## ` headings, in order:

| Heading | Required |
|---|---|
| `SITUATION（状況）` | Required |
| `TASK（タスク）` | Required |
| `ACTION（アクション）` | Required |
| `RESULT（結果）` | Required |
| `学び` | Optional, after the four |

The line that opens with `応募先の評価基準:` quotes the criterion in the wording of its source. The figures and words belong to the employer. The validator therefore leaves the first such line before the first heading out of the comparison with the answers. Any later line with the same opening is compared as a body line.

## Validation (validate_episode.py)

```
python validate_episode.py <episode.json> --answers <answers.md> [--notes <notes.md> [--target <file> ...]] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL.

The script compares four kinds of items with the answers: figures, words in Latin letters, katakana words and names. It reads them as `scripts/validate_document.py` does, and the section Validation of `references/procedure-documents.md` defines each kind. Kanji and hiragana wording, the order of the sentences and the 文体 are free. The record and the notes can therefore turn spoken answers into written sentences.

`--target` is optional and repeatable, and it belongs to `--notes`. A file ending in `.json` is read as the strings it holds. Any other file is read as text. With no `--target`, the notes are compared with the answers alone.

ERROR:

- the record fails to parse as JSON, or the root is a value other than an object
- a field is missing or breaks its rule in the tables above
- `episode_id` differs from the file name without `.json`
- a field named in `not_recalled` holds text
- the answers file is empty or cannot be read
- a string of the record holds a figure or a Latin word or a katakana word or a name that the answers lack (the message gives the field path)
- `--target` is given without `--notes`, or a `--target` file cannot be read
- (with `--notes`) the first non-empty line lacks the `# ` title form
- (with `--notes`) a `## ` heading lies outside the fixed set, with or without spaces before it
- (with `--notes`) one of the four required headings is missing or out of order
- (with `--notes`) a figure in the title or a body line is absent from the answers
- (with `--notes`) a word or a name in the title or a body line is absent from the answers and from every target
- (with `--notes`) a line outside the fixed headings holds an `item` of `confidential`

WARN:

- `schema_version` is outside the known versions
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
