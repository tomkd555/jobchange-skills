# career/map.json specification (career-map-format)

The canonical specification of the career map. The map lists the jobs and projects of the user's career that are named in the documents and in the memo of the user. It holds one entry for each of them with the sentences of those files. It shows what the files state. The documents hold an outline of each job. The user is asked for the work they leave out in the inventory of the episode organisation. The main session writes the map in Step 0 of the episode organisation (`references/procedure-episode-organize.md`). The organisation reads the map for the inventory, for the period of a record and for the cue lines. The interview preparation (`references/procedure-episodes.md`) reads it as well. `scripts/validate_career_map.py` checks a map against its sources.

Location: `{DATA_ROOT}/career-private/career/map.json`. It lies beside `career/sources/`. That folder holds the texts the map quotes. The sources are these files:

- `resume.md` (the 履歴書)
- `cv.md` (the 職務経歴書)
- `chronology.md` (the user's chronology in bullet points, with each addition or correction appended as the user wrote it)
- `memo.md` (the user's standing memo about their work, with each later memo appended)

Each file holds the text as the user gave it. All of them state the user's career. They are therefore personal information and live under `career-private/`. An agent with web tools never receives their path or their content.

Every string of the map is a quotation: a stretch of a source that occurs there word for word. The map holds no paraphrase and no value the sources lack.

## Overall structure

```json
{
  "schema_version": "1.1",
  "built_at": "2026-12-12",
  "sources": ["resume", "cv"],
  "entries": [
    {
      "entry_id": "c01",
      "label": {"quote": "予約管理サービスの運用", "source": "cv"},
      "period": {"quote": "2024 年 4 月から 9 月", "source": "cv"},
      "statements": [
        {"field": "role", "quote": "夜間対応の当番の取りまとめ", "source": "cv"},
        {"field": "result", "quote": "夜間の呼び出しを月 12 件から 3 件に削減", "source": "cv"}
      ]
    }
  ],
  "context": [
    {"kind": "employer", "quote": "事業内容: おおおの開発と運用（従業員数 120 名）", "source": "cv"}
  ],
  "outside": {"resume": [1, 2, 3, 4]}
}
```

## Fields

The fields below are required, apart from `context`.

| Field | Rule |
|---|---|
| `schema_version` | `"1.1"`. `"1.0"` has no `context` and stays known. Another value is WARN |
| `built_at` | A real date `YYYY-MM-DD` |
| `sources` | One or more of `resume`, `cv`, `chronology`, `memo`, each once. Each is passed to the validator as `--source {path}`, and the file name without `.md` is the source name |
| `entries` | One or more entries. An entry is a job or a project: work that the user did over a period. The employer is no entry |
| `entry_id` | `c` plus two digits, unique. A rebuilt map keeps the id of every row it already had, and a new row takes the next free number |
| `label` | `{quote, source}`: the job or project in the document's words. A line that names the employer alone is no label |
| `period` | `{quote, source}` or `null` |
| `statements` | Array, empty allowed, of `{field, quote, source}` |
| `field` | The field of the episode record the sentence bears on, from the list below |
| `quote` | Non-empty string that occurs in its source. The comparison runs after NFKC and ignores spaces, line breaks and zero-width characters. An occurrence whose ends cut a number does not count: the quote starts with a digit that follows a digit, `.` or `,` in the source, or ends with a digit that a digit, or `.` or `,` and a digit, follows. One clean occurrence is enough |
| `source` | One of the names in `sources` |
| `context` | Optional. Array, empty allowed, of `{kind, quote, source}`: the sentences of the documents that describe the employer or sum up several jobs. `quote` and `source` follow the rules above |
| `kind` | `employer` or `summary`, from the list below |
| `outside` | Object. It maps each source name to an array of 1-based line numbers. These are the lines the map leaves out on purpose. They cover contact details and education. They also cover licences, 志望動機 and 本人希望. A line of the memo is left out when it does not give any work or leaves its job open. A line of a document is left out when the user corrected it in `chronology.md`. The map then quotes the correction from `chronology`. Lines are counted by LF |

### Statement fields

| Field | The sentence bears on |
|---|---|
| `period` | When the work happened |
| `situation` | The circumstances and the work |
| `role` | The user's own position and responsibility |
| `task` | The goal |
| `success_measure` | How success was judged |
| `constraints` | What made the work hard |
| `result` | The result, with its figures |
| `action` | What the user did |
| `other` | A sentence that fits no other field |

Assigning a sentence to a field is the procedure's inference. It decides where the procedure uses the sentence, and the user sees the sentence itself. The organisation procedure uses the quotations of an entry in three ways:

- The `action` and `result` statements are the first lines of its inventory. The one that seeded a candidate fills fields in the record of that candidate without a question. These are `task`, `actions` and `result`. It fills the parts it states.
- The `period` of the entry fills `period` without a question in each record of the entry whose account does not give a period.
- The first `situation` statement and the first `role` statement are the cue lines of the questions on those fields.

### Context kinds

| Kind | The sentence |
|---|---|
| `employer` | Describes the employer: its name with the period of employment, an item of the company outline (事業内容, 設立, 資本金, 売上高, 従業員数 and the like), or a line of joining, assignment, transfer, promotion or leaving |
| `summary` | Sums up several jobs: a sentence of 職務要約, 自己PR or 活かせる経験・知識・技術. A sentence of these sections that states work of one job is a statement of that entry |

A sentence in `context` belongs to no entry. The episode organisation writes no candidate from it and shows it in no cue line. Its quote counts for the coverage of its source, as the quote of an entry does.

## Validation (validate_career_map.py)

```
python validate_career_map.py <map.json> --source <file> [--source <file> ...] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL.

Each `--source` file is read as UTF-8 text. Its name without `.md` is the source name that `sources`, `source` and `outside` use. The script reads figures, Latin words, katakana words and names as `scripts/validate_document.py` does, and the section Validation of `references/procedure-documents.md` defines each kind.

ERROR:

- the map fails to parse as JSON, or the root is a value other than an object
- a field is missing or breaks its rule in the tables above
- `context` is a value other than an array, or an element lacks `kind`, `quote` or `source` or breaks its rule
- a name in `sources` has no `--source` file, or a `--source` file cannot be read
- a `quote` is absent from its source
- a line number in `outside` lies beyond the last line of its source
- a `--source` file has a name (the file name without `.md`) that `sources` lacks. As a result, an addition in `chronology.md` or `memo.md` is never left unchecked

WARN:

- `schema_version` is outside the known versions
- the `label` of an entry or the quote of a statement opens with an item of the company outline: 事業内容, 設立, 資本金, 売上高 or 従業員数, after any leading symbols. The sentence belongs in `context` with the kind `employer`. A sentence such as 「設立準備室の立ち上げを担当」, where the item is part of a longer word, gives no message
- a line of a source, outside `outside`, holds a figure, a Latin word, a katakana word or a name that no quote of that source holds, entries and `context` taken together. The message gives the source and the line number
- an entry has `period` `null`

Lines are counted by LF alone: a form feed, U+2028 or NEL inside a line does not start a new line, and a trailing CR is not part of the line. Each coverage message names the source and the 1-based line number. A line that holds none of the four kinds of items never causes a WARN. Each WARN goes into an entry, into `context` or into `outside` in the next round of the map.
