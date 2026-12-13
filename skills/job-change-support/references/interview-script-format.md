# interview/{scope}/{question id} specification (interview-script-format)

The canonical specification of the three files that hold the user's answer to one interview question: the memo, the answer record and the script. The script procedure (`references/procedure-interview-scripts.md`) writes them in the main session. `scripts/validate_script.py` checks a record against this specification and against the memo, and it checks a script against the record, the memo and the rules of spoken wording. `scripts/interview_status.py` lists the state of every answer.

Location: `{DATA_ROOT}/career-private/interview/{scope}/`. The files state the user's career and the user's reasons for a job change. They are personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

| File | Holds |
|---|---|
| `{question id}.memo.md` | What the user wants to say, as the user wrote it |
| `{question id}.json` | The answer record: the points of the memo, sorted into the elements of the answer template |
| `{question id}.md` | The script: the answer as spoken lines, the cue lines and the lines for follow-up questions |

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

A line that quotes a sentence of a document or of a stored episode that the user confirmed for this answer is a quotation line:

```markdown
> 職務経歴書: 夜間の呼び出しを月 12 件から 3 件に削減
> e001: 手順の分割と検証の項目は自分が決めた
```

The name before the colon is 履歴書, 職務経歴書, 経歴の箇条書き or an episode id. The user's reply follows as the next paragraph. A quotation is part of the memo, so its figures and names count as the user's words when the record and the script are compared.

The memo is the log of what the user said. The record is its index in the order of the template. The script is the same content as spoken lines.

## The answer record

```json
{
  "schema_version": "1.0",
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
  "episodes": []
}
```

The keys of `elements` in this example are placeholders. The elements of each template are in `references/interview-question-templates.md`.

All fields are required.

| Field | Rule |
|---|---|
| `schema_version` | `"1.0"`. Another value is WARN |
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

The lines under 台本 and 追加で聞かれたら are the spoken lines. The title, the line that names the answer and the `### ` lines belong to the question, and the checks leave them out.

## Validation (validate_script.py)

```
python validate_script.py <record.json> --memo <memo.md> [--memo <file> ...] [--script <script.md> [--target <file> ...]] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL.

`--memo` is repeatable. The first is the memo file of the answer. The answers file of each episode in `episodes` and each document under `career/sources/` that the memo quotes are passed as further `--memo` files. `--target` is optional and repeatable, and it belongs to `--script`. A file ending in `.json` is read as the strings it holds.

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
- `--target` is given without `--script`, or a `--target` file cannot be read

WARN on the record:

- `schema_version` is outside the known versions
- a required element is open

ERROR on the script:

- the first non-empty line lacks the `# ` title form
- the line that names the answer is missing, or one of its four values differs from the record
- a `## ` heading lies outside the fixed set, is out of the fixed order or occurs twice
- 台本 or 要点 is missing, or 台本 has no spoken line
- a spoken line is a bullet, a numbered item, a table row or a quotation line
- a line under 要点 does not start with `- `
- a sentence of a spoken line ends in である, であった, のだ, だった or だ
- a spoken line holds wording that a row of the wording table marks ERROR
- a figure under a heading is absent from the memo files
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

## List of the answers (interview_status.py)

```
python interview_status.py <interview directory> [--json]
```

Exit code 0 means that the list was printed. A directory that does not exist gives an empty list. Exit code 2 means that the directory or the catalog cannot be read.

The script reads every folder of the directory that is named `common` or by a posting id. It prints what the files hold and rates nothing.

| Block of the output | Holds |
|---|---|
| One table per scope | One row per question: the id, the question, the template, whether the memo, the record and the script exist, the required elements that are open and the date of the last change |
| 作成中 | The questions with a memo and no record |
| 台本のない定番の質問（共通） | The core questions of the catalog with the scope `common` that have a script in no folder |
| 台本のない定番の質問（応募先ごと） | The core questions with the scope `posting`, each with the posting folders that lack its script |
| 読み取れなかった項目 | A record that fails to parse, a record with an unknown template and a folder with another name |
