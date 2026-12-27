# interview/{scope}/{question id} specification (interview-script-format)

The canonical specification of the three files that hold the user's answer to one interview question: the memo, the answer record and the script. It also specifies the story file, which records whether three of the answers connect. The script procedure (`references/procedure-interview-scripts.md`) writes them in the main session. `scripts/validate_script.py` checks a record against this specification and against the memo. It checks a script against the record, the memo and the rules of spoken wording. `scripts/validate_story.py` checks a story file. `scripts/interview_status.py` lists the state of every answer and prints the final checklist of one scope.

Location: `{DATA_ROOT}/career-private/interview/{scope}/`. The files state the user's career and the user's reasons for a job change. They are personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

| File | Holds |
|---|---|
| `{question id}.memo.md` | What the user wants to say, as the user wrote it |
| `{question id}.json` | The answer record: the points of the memo, sorted into the elements of the answer template |
| `{question id}.md` | The script: the answer as spoken lines, the cue lines and the lines for follow-up questions |
| `story.json` | The story file of the scope: the answers that tell the story of the job change and the state of each link between them |

The record lies outside `references/field-catalog.md`, and `scripts/export_flat.py` keeps writing the four catalog types.

## Scope and question id

`{scope}` is the folder of the answer.

| Scope | Holds |
|---|---|
| `common` | An answer the user gives to any employer |
| `{posting id}` | An answer for one posting. The posting id has the form of `references/posting-check-format.md` |

`{question id}` names the question.

| Form | The question |
|---|---|
| `S` plus three digits | A question of the catalog `references/interview-question-templates.md` |
| `Q` plus two digits | A row of the question table `talks/{posting id}/questions.md`. Its scope is that posting id |
| `X` plus two digits | A question the user wrote, the next free number in the folder |

A catalog question with the scope `posting` in the catalog depends on the employer, and its answer lives under a posting id. A catalog question with the scope `common` lives under `common`. The user can ask for a version of it for one posting, which lives under that posting id beside the common one. A draft of a `posting` question that is written before any posting check is stored lives under `common`.

## The memo file

`{question id}.memo.md` holds what the user wants to say in answer to the question, one entry per paragraph in the order given. The wording, the figures and the symbols stay as the user wrote them: bullet points, fragments, one sentence or a long paragraph. The question text is left out, and so is a choice made in an AskUserQuestion. An answer to a question of the procedure, a correction and a sentence the user rewrote in the script are appended as new paragraphs.

A quotation line quotes one sentence or one bullet line. Its source is a document or the user's memo about their work or a stored record for this answer. The script procedure adds it in Step 1. The user confirms or corrects it on the draft:

```markdown
> 職務経歴書: 夜間の呼び出しを月 12 件から 3 件に削減
> e001: 手順の分割と検証の項目は自分が決めた
> メモ: 手順書の見直しに力を入れた
```

The name before the colon is 履歴書, 職務経歴書, 経歴の箇条書き, メモ or an episode id. メモ stands for `career/sources/memo.md`, the file of the user's memo about their work. The user's reply follows as the next paragraph. Quotations are part of the memo. Their figures and names therefore count as the user's words in the comparison of the record and the script.

The memo is the log of what the user said. The record is its index in the order of the template. The script is the same content as spoken lines.

## The answer record

```json
{
  "schema_version": "1.1",
  "question_id": "S006",
  "question": "転職理由を教えてください",
  "template": "leaving_reason",
  "scope": "common",
  "recorded_at": "2026-12-13",
  "updated_at": "2026-12-13",
  "seconds": 60,
  "elements": [
    {"key": "conclusion", "points": ["設計の段階から関わりたい"]},
    {"key": "background", "points": ["今は運用が中心", "設計は別の部署が決める"]},
    {"key": "attempt", "points": []},
    {"key": "next", "points": ["設計と運用の両方を担当できる仕事"]}
  ],
  "left_out": ["attempt"],
  "settled": ["no_figure"],
  "episodes": [],
  "read_aloud": {"date": "2026-12-14", "seconds": 62, "confirmed": ["on_point", "natural", "leave_aim"]}
}
```

The keys of `elements` in this example are placeholders. The elements of each template are in `references/interview-question-templates.md`.

`read_aloud` is optional, and the other fields are required.

| Field | Rule |
|---|---|
| `schema_version` | `"1.1"`. Version `"1.0"` is the form without `read_aloud`, and its records pass as well. Another value is WARN |
| `question_id` | One of the three forms above, equal to the file name without `.json`. An `S` id is a question of the catalog |
| `question` | Non-empty string: the question in the wording the answer is written for |
| `template` | The id of a template of the catalog. For an `S` id it is the template the catalog gives the question |
| `scope` | `common` or a posting id, equal to the name of the folder. A `Q` id has a posting id |
| `recorded_at` | A real date `YYYY-MM-DD`: the day the record was first written |
| `updated_at` | A real date `YYYY-MM-DD`: the day of the last change |
| `seconds` | Integer from 10 to 300: the length of the spoken answer the script aims at. The template gives the usual value, and the user can state another |
| `elements` | Array with one element object per element of the template, in the template's order |
| `left_out` | Array of element keys of the template, each once: the elements the user chose not to speak about |
| `settled` | Array of check keys of the catalog, each once: the checks the user closed with the memo as it is |
| `episodes` | Array of episode ids (`e` plus three digits), each once: the stored episodes whose answers the memo quotes or the script draws on |
| `read_aloud` | Optional. `null` or absent while the user has not read the script aloud. Otherwise the object of the section Reading aloud |

### An element object

| Field | Rule |
|---|---|
| `key` | The key of the template element |
| `points` | Array of non-empty strings: the points of the memo that belong to the element, in the user's wording, in the order to speak them. Empty when the memo holds nothing for the element |

### Open and closed elements

| State | `points` | `left_out` | Meaning |
|---|---|---|---|
| Filled | One or more | Lacks the key | The memo holds content for the element |
| Closed by the user | Empty | Holds the key | The user answered 話さない. The element is never asked again, and the script leaves it out |
| Open | Empty | Lacks the key | The element has not been asked, or the user answered あとで. A later sitting asks it when the template marks the element as required |

An optional element that is open is not asked. It is filled when the memo holds content for it.

### Reading aloud

`read_aloud` records that the user read the script aloud. It holds the day, the time the user measured and the self-checks the user confirmed. The values are the user's own report. The script procedure writes them as reported (`references/procedure-interview-scripts.md`, Reading aloud).

| Field | Rule |
|---|---|
| `date` | A real date `YYYY-MM-DD`: the day the user reported the reading |
| `seconds` | Integer from 1 to 600: the time the user measured. `null` when the user gave no time |
| `confirmed` | Array of keys of the table `Self-checks` of the catalog, each once: the points the user confirmed. Each key applies to the template of the record |

A change to 台本 after the reading sets `read_aloud` back to `null`. The user then reads the new text aloud.

## The script file

```markdown
# 転職理由を教えてください

質問: S006 / 型: leaving_reason / 範囲: common / 目安: 60 秒

## 台本
設計の段階から関わる仕事がしたいと考えたのが、転職の理由です。
今の仕事は運用が中心で、設計は別の部署が決めています。

## 要点
- 設計から関わりたい
- 今は運用が中心

## 追加で聞かれたら
### 今の職場で設計に関わる方法はなかったのですか。
上司に相談しましたが、部署の役割が分かれていて、異動の枠はありませんでした。
```

- The first non-empty line is the title `# {question}`.
- The line before the first heading names the answer: `質問: {question id} / 型: {template} / 範囲: {scope} / 目安: {n} 秒`. The four values equal those of the record. The separators can be full-width.
- The fixed `## ` headings, in order:

| Heading | Required | Holds |
|---|---|---|
| `台本` | Required | The answer as spoken lines. One sentence or more per line, and a line break ends a sentence |
| `要点` | Required | The cue lines: the key words of the answer in the order spoken, one per line, each line starting with `- `. Seven lines at most |
| `追加で聞かれたら` | Optional | The lines for follow-up questions. Each `### ` line is a follow-up question, and the spoken lines under it are its answer |

The lines under 台本 and 追加で聞かれたら are the spoken lines. The title and the line under it belong to the question. The `### ` lines under 追加で聞かれたら belong to it as well. The checks leave them out.

## The story file

`story.json` belongs to one scope. It records whether the answers to 転職理由, 志望理由 and 将来ビジョン tell one story. The user judges each link, and the file keeps the user's answer (`references/procedure-interview-scripts.md`, The story of three answers). The user's sentences stay out of the file. A circumstance that the user gives for a link that fails goes into the memo of an answer.

```json
{
  "schema_version": "1.0",
  "scope": "sample-shoji-20261201-01",
  "recorded_at": "2026-12-15",
  "updated_at": "2026-12-15",
  "answers": {
    "leaving": "common/S006",
    "motivation": "sample-shoji-20261201-01/S019",
    "vision": "common/S080"
  },
  "links": [
    {"key": "leaving_to_motivation", "state": "connected"},
    {"key": "motivation_to_vision", "state": "supplemented"},
    {"key": "vision_to_leaving", "state": "open"}
  ]
}
```

The fields below are required.

| Field | Rule |
|---|---|
| `schema_version` | `"1.0"`. Another value is WARN |
| `scope` | `common` or a posting id, equal to the name of the folder |
| `recorded_at` | A real date `YYYY-MM-DD`: the day the file was first written |
| `updated_at` | A real date `YYYY-MM-DD`: the day the user last answered a link |
| `answers` | Object with the three keys `leaving`, `motivation` and `vision`. Each value refers to one answer in the form `{scope}/{question id}`. The scope is `common` or the scope of the file |
| `links` | Array of three link objects with the keys `leaving_to_motivation`, `motivation_to_vision` and `vision_to_leaving`, in this order |

The record of each answer exists, and its template fits the role.

| Role | Template of the record |
|---|---|
| `leaving` | `leaving_reason` |
| `motivation` | `motivation` |
| `vision` | `career_plan` or `after_joining` |

| `state` of a link | Meaning |
|---|---|
| `connected` | The user answered つながる |
| `supplemented` | The user answered つながらない and gave the circumstance that explains the gap. The memo of one answer holds it |
| `open` | The link has not been asked, or the user answered あとで. A link also stays `open` after つながらない until a circumstance or a change fills the gap |

### Validation (validate_story.py)

```
python validate_story.py <story.json> [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL. The script reads the records that `answers` names from the folders beside the folder of the file.

ERROR:

- the file fails to parse as JSON, or the root is a value other than an object
- a field is missing or breaks its rule in the tables above
- `scope` differs from the name of the folder
- a value of `answers` has another form
- a value of `answers` refers to a scope other than `common` and the scope of the file
- the record of an answer cannot be read, or its template does not fit the role
- `links` differs from the three keys or from their order, or a `state` is outside the three values

WARN:

- `schema_version` is outside the known versions
- a link is `open`
- the `updated_at` of an answer's record is later than the `updated_at` of the story file: the answer changed after the user judged the links

## Validation (validate_script.py)

```
python validate_script.py <record.json> --memo <memo.md> [--memo <file> ...] [--script <script.md> [--target <file> ...]] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL.

`--memo` is repeatable. The first is the memo file of the answer. The answers file of each episode in `episodes` is passed as a further `--memo` file. So is each file under `career/sources/` that the memo quotes (`memo.md` included). `--target` is optional and repeatable, and it belongs to `--script`. A file ending in `.json` is read as the strings it holds.

The script compares four kinds of items with the memo files: figures, words in Latin letters, katakana words and names. It reads them as `scripts/validate_document.py` does, and the section Validation of `references/procedure-documents.md` defines each kind. Kanji and hiragana wording, the order of the sentences and the 文体 are free. The script can therefore turn the fragments of a memo into spoken sentences. A word that the question itself holds passes, because it is the interviewer's word.

The templates, the questions and the check keys come from `references/interview-question-templates.md`. The wording rules come from the table `Wording the script checks` of `references/spoken-style.md`. A change to either table changes the validation.

ERROR on the record:

- the record fails to parse as JSON, or the root is a value other than an object
- a field is missing or breaks its rule in the tables above
- `question_id` differs from the file name, or `scope` differs from the name of the folder
- an `S` id is absent from the catalog, or its `template` differs from the catalog's
- `elements` differs from the keys of the template or from their order
- a key of `left_out` names an element that holds points
- the memo files are empty or cannot be read
- a point holds a figure, a Latin word, a katakana word or a name that the memo files lack (the message gives the field path)
- `read_aloud` is a value other than `null` and an object
- `read_aloud` lacks `date`, `seconds` or `confirmed`
- a field of `read_aloud` breaks its rule in the table of the section Reading aloud
- a key of `read_aloud.confirmed` is absent from the self-checks that apply to the template, or occurs twice
- `--target` is given without `--script`, or a `--target` file cannot be read

WARN on the record:

- `schema_version` is outside the known versions
- a required element is open
- `read_aloud.seconds` is above the `Limit` of the template

ERROR on the script:

- the first non-empty line lacks the `# ` title form
- the line that names the answer is missing, or one of its four values differs from the record
- another line stands before the first `## ` heading
- a `## ` heading lies outside the fixed set, is out of the fixed order or occurs twice
- 台本 or 要点 is missing, or 台本 has no spoken line
- a spoken line is a bullet, a numbered item, a table row or a quotation line
- a line under 要点 does not start with `- `
- a sentence of a spoken line ends in である, であった, のだ, だった or だ
- a spoken line holds wording that a row of the wording table marks ERROR
- a figure under a heading is absent from the memo files. The count that announces an order (`N つあります`, `N 点あります`, `N つ目`) is left out of this check
- a word or a name under a heading is absent from the memo files, from the question and from every target

WARN on the script:

- a word or a name comes from a target file alone
- a sentence of a spoken line does not end in a です・ます form
- a sentence of a spoken line is longer than 60 characters, counted without spaces
- a spoken line holds a symbol that cannot be said aloud: a bracket, 「・」, a slash, an arrow, 「※」, 「＝」, a colon, 「〜」 or a mark of emphasis
- a spoken line holds wording that a row of the wording table marks WARN
- three sentences in a row under 台本 end in the same form
- the lines under 台本 are shorter or longer than the range of `seconds`: 250 to 300 characters a minute, counted without spaces
- 要点 has no line, or more than seven lines

A wording row is reported once per script, at the first line it matches. Each message on a line of the script gives the number of that line, counted by LF.

With `--script`, the report closes with the length of 台本 in the form `台本: {n} 字、目安 {秒} 秒`. `{n}` is the count of characters without spaces, and `{秒}` is `seconds` of the record. `--json` gives the two values as `characters` and `seconds`.

## List of the answers (interview_status.py)

```
python interview_status.py <interview directory> [--json]
python interview_status.py <interview directory> --checklist <scope> [--talks <talks directory>] [--json]
```

Exit code 0 means that the list was printed. A directory that does not exist gives an empty list. Exit code 2 means that the directory or the catalog cannot be read. It is also the code for a `<scope>` other than `common` and a posting id.

The script reads every folder of the directory that is named `common` or by a posting id. It prints what the files hold and rates nothing.

| Block of the output | Holds |
|---|---|
| One table per scope | One row per question with its id, its wording and its template. The row shows whether the memo, the record and the script exist. It also shows the open required elements and the date of the last change. The reading aloud appears with its day and its measured time |
| つながりの記録, under the table of a scope with a story file | The state of each link, and each message of `validate_story.py` |
| 作成中 | The questions with a memo and no record |
| 台本のない定番の質問（共通） | The core questions of the catalog with the scope `common` that have a script in no folder |
| 台本のない定番の質問（応募先ごと） | The core questions with the scope `posting`, each with the posting folders that lack its script |
| 読み取れなかった項目 | This covers a record that fails to parse and a record with an unknown template. It covers a folder with another name and a `read_aloud` without a real `date`. It covers a `.json` or `.md` file of a scope folder that is neither `story.json` nor a file form of an answer. Directly under the interview directory, it covers such a file of any other name than `story.json` |

### The final checklist

`--checklist` prints the checklist of one scope: `common` or a posting id. Its items are the rows of the table `Final checklist` of the catalog. For each item the script takes the first answer with a script. It tries the questions of the row in their order. For each question it tries the folder of the scope before `common`. With no script, it takes the first answer with a memo or a record by the same order.

| Block of the output | Holds |
|---|---|
| 回答 | One row per item with its question id and the folder of the answer. The row shows whether the script exists, the open required elements and the day of the reading aloud. The measured time stands beside the length and the limit of the template. The last cell counts the self-checks confirmed out of those that apply to the template |
| 一貫性 | The state of each link of the story file of the scope, and each message of `validate_story.py` |
| 企業への質問 | The number of questions in the record of the template `reverse_questions`: the points of `question_1`, `question_2`, `question_3` and `reserve`. Printed when that record exists |
| 模擬面接 | The number of `.md` files directly under `<talks directory>/<scope>/mock/`, and the name of the newest. Printed with `--talks` for a posting id |
| 残っている項目 | One line for each thing the files lack, with the count in the heading |
| 読み取れなかった項目 | The lines of the plain list for the folders the checklist reads: the folder of the scope and `common`. Printed when there is one |

The lines under 残っている項目. With `--json`, each is an object with `code`, `item` and `text`:

| Code | Line | Printed when |
|---|---|---|
| `no_script` | 台本がない | The item has no script. No other line is printed for the item |
| `open_element` | 必須の要素「…」の要点がない | A required element of the record is open |
| `not_read` | 音読の記録がない | The script exists and `read_aloud` is `null` or absent. The lines `changed_after_read`, `over_limit` and `self_checks_open` are left out |
| `changed_after_read` | 音読のあとに回答が変わった | `updated_at` of the record is later than `read_aloud.date` |
| `over_limit` | 計った時間 n 秒が上限の m 秒を超えている | `read_aloud.seconds` is above the `Limit` of the template |
| `self_checks_open` | 自分で確かめる点が n 件残っている | A self-check that applies to the template is absent from `read_aloud.confirmed` |
| `no_story` | つながりの記録がない | The scope has no story file |
| `story_error` | つながりの記録に ERROR が n 件ある | `validate_story.py` reports an ERROR. The lines `link_open` and `story_changed` are left out |
| `link_open` | 「…」の確認が残っている | A link is `open`. One line per link |
| `story_changed` | つながりを確かめたあとに回答が変わった | The record of an answer is newer than the story file |
| `few_questions` | 質問が n 個ある。5 個以上を用意する | The record of the template `reverse_questions` holds fewer than five questions |
| `no_mock` | 記録がない | `--talks` is given for a posting id, and the folder of the mock interviews is empty or absent |

The checklist states what the files hold. It rates no answer, and a self-check is confirmed by the user alone.
