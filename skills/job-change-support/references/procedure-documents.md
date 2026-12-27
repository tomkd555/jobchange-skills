# Application document procedure

Rewrites application text the user has already written so that it answers one posting: the 自己PR of a 履歴書, and the 職務要約 and the 自己PR of a 職務経歴書. It runs in the main session only, with no agent, so no web tool receives what the user wrote about their career. A script then compares every figure and name of the rewritten text with the text the user supplied.

## Principles

1. **The user's text is the only source of career facts.** The rewritten text takes career facts from the original text or from the memo that comes with the request. Career facts are each period, figure, role, name and result. The procedure reads career facts from that text alone and does not open a stored file for them. Examples are the files `profile.json`, `profile_interview_notes.md` and `self_pr.md`. A file that an earlier run left under `documents/` is another example. So are the files under `career/`, `episodes/` and `talks/`. A stored file is the original text when the request says so.
2. **The order and the emphasis follow the posting.** The rewrite selects, orders and rewords what the user wrote. The reply lists each requirement that has no match in that text, and the rewrite adds nothing for it.
3. **Words about the company come from the posting check and the research report.** They appear in sentences about the company. A figure enters the rewritten text from the user's text alone.
4. **A script checks the result.** `scripts/validate_document.py` reports every figure and name that the original text and the memo lack. A FAIL is settled by rewriting the sentence from the user's text. The check of the rewritten text is this script alone.
5. **The user sends.** The procedure writes files under `career-private/documents/`. Copying the text into a form or a document, and applying, stay with the user.
6. **The text is stored as the user gave it.** A salary is never asked for. The user's own text may state one, and the files under `documents/` keep it unchanged. These files stay in the main session.

## Data layout

| Path | Contents | Written by |
|---|---|---|
| `companies/{slug}/postings/{posting id}/posting-check.json` | The posting's terms and requirements. `references/posting-check-format.md` | read here; written by the posting check |
| `companies/{slug}/research/{YYYYMMDD}/report.md`, `report.ja.md` | The company research report and its Japanese translation | read here when a run exists; written by the company research |
| `career-private/documents/{posting id}/{section}.original.md` | The original text of one section, as the user gave it | main session |
| `career-private/documents/{posting id}/{section}.memo.md` | The memo of the request, as the user wrote it | main session |
| `career-private/documents/{posting id}/{section}.md` | The rewritten text of the section | main session |

`{section}` is one of three keys:

| Key | Section |
|---|---|
| `resume-self-pr` | 履歴書の自己PR |
| `cv-summary` | 職務経歴書の職務要約 |
| `cv-self-pr` | 職務経歴書の自己PR |

Each of the three files holds the body text alone, with no heading. A second run for the same posting and section replaces the three files of that section. Files that version 1.x left directly under `documents/` stay where they are, and this procedure opens none of them.

## Procedure

### Step 1 Intake

1. Identify the posting: a posting id in the request or the conversation, or a company name resolved through the section Company slug resolution of SKILL.md.
2. Identify the sections the request names, by the table above. When the request gives a document alone (「職務経歴書を直して」), it covers the sections of that document for which the user supplies text.
3. Take the original text of each section from the request: pasted text, or a text or Markdown file the request names. When a section has no original text, ask for it in a plain message and continue once the user supplies it.
4. Take the memo from the request: the points the user wants stressed and the facts the user adds, in the user's words. A request without such points has an empty memo.
5. Write `{section}.original.md` and `{section}.memo.md` with the text unchanged: wording, figures, line breaks and symbols as given.

### Step 2 The target material

1. Find `companies/{slug}/postings/{posting id}/posting-check.json`. When the request gives a company name alone and the company has one posting check, use it and state its `job_title` in the reply. With two or more and no posting id in the request, ask which posting in one AskUserQuestion call, with the posting ids and their `job_title` as options.
2. A posting without a posting check gets one first: run `references/procedure-posting-check.md` for it, then continue here with its posting id. This covers a posting that arrives as a URL, as pasted text or as a scout mail.
3. Find the newest `companies/{slug}/research/{YYYYMMDD}/` that holds `report.md`. Read `report.md`, and read `report.ja.md` for the Japanese spelling of names when the run holds it. A company without a research run continues on the posting check alone.
4. Read from the posting check `job_title`, `industry`, `requirements_must`, `requirements_want` and their `quote`. Read from the report the sentences on what the company is and on the work in the posted role.

### Step 3 Requirements against the user's text

List the must requirements of the posting, then its want requirements. Add the work the report describes for the role. Beside each one, quote the sentences of the original text and the memo that match it. A requirement with no such sentence gets 記述なし. This list becomes the table of the reply.

### Step 4 Rewrite

Write each section once with the Write tool to `{section}.md`:

- Open with the sentences that match the must requirements. Next come the sentences for the want requirements. Shorten or drop what no requirement calls for.
- Copy every figure with its counter as the user wrote it: 5名 stays 5名, 3か月 stays 3か月. Take no figure from the target material.
- Copy every name as the user spelled it. Names include employers, products, technologies and qualifications.
- Take each word in Latin letters or katakana from the original text, the memo or the target material.
- Use a word taken from the target material in a sentence about the company (貴社の…), with the wording of the posting check or the report.
- Keep the 文体 of the original text, and keep the length within the original's unless the user states a length.
- Claim an ability, a role or a result only where the user's text states it.

### Step 5 Validate

```bash
python {SKILL_DIR}/scripts/validate_document.py {DOC}/{section}.md --original {DOC}/{section}.original.md --memo {DOC}/{section}.memo.md --target {POSTING}/posting-check.json --target {RUN}/report.md --target {RUN}/report.ja.md
```

`{DOC}` = `{DATA_ROOT}/career-private/documents/{posting id}`, `{POSTING}` = `{DATA_ROOT}/companies/{slug}/postings/{posting id}`, `{RUN}` = the research run of Step 2. Pass each of the two report files that the run holds, and leave both out when the company has no run.

| Result | Action |
|---|---|
| ERROR | The item is in neither the original text nor the memo. Rewrite the sentence from the user's text and run the script again. When the user says the item is true, append the user's sentence to `{section}.memo.md` as written and run the script again |
| WARN | The word or name comes from the target material. Keep it where the sentence is about the company. Where the sentence is about the user's career, rewrite it from the user's text |
| PASS | Go to Step 6. The remaining WARN items go into the reply |

`{section}.original.md` stays as written in Step 1 through every rerun.

### Step 6 Reply

Reply in Japanese, conclusion first, built from the files of this run:

1. **書き換え後の文章:** the text of each section under its Japanese name.
2. **求人の要件との対応:** one row per requirement of Step 3. The columns are 要件, 出典 (the posting check field or the report), 対応する記述 (the user's sentence) and 書き換え後の使用箇所. Then the requirements marked 記述なし, in one list.
3. **検証:** the result line of `validate_document.py`, and each WARN item as 応募先の資料から取った言葉.
4. The paths of the files written.

Leave the decision to apply, and any advice on what experience to gain, out of the reply.

## Validation (validate_document.py)

```
python validate_document.py <rewritten text> --original <original text> [--memo <memo>] [--target <target material> ...] [--json]
```

Exit code 0 is PASS (WARN alone counts as PASS), 1 is FAIL. A `--target` file ending in `.json` is read as the strings it holds, and the other files are read as text. A line break inside a Japanese word of a source is closed up. The script normalises each text with NFKC before the comparison, so full-width and half-width forms match.

The script reads four kinds of items in the rewritten text:

| Kind | What the script reads | Present in a source when |
|---|---|---|
| 数値 | Arabic digits with separators and decimals. A following scale character (十 百 千 万 億 兆) multiplies the value. For example, 3千 equals 3000. The counter follows the digits in one of three forms. The first is a character of `COUNTERS` in the script or か月 in any spelling. A space before it is optional. The second is Latin letters attached to the digits. The third is one kanji or katakana character attached to them. A kanji numeral counts when a `COUNTERS` character or か月 follows it directly. Thus 三年 equals 3年. A single 一, 万, 億 or 兆 is read as a word. So are 十分 and 十二分. A counter or か月 at the start of a source line belongs to the figure that ends the line before it | the source has the same value with the same counter or it has the value while the rewritten figure has no counter |
| 英字の言葉 | A run of Latin letters, with its inner dots and trailing `+` or `#`. Digits beside it are read as a figure | the source has the same word, case ignored |
| カタカナの言葉 | Two or more katakana in a row | the source contains it |
| 名称 | The name after a corporate form such as 株式会社 or 一般社団法人. The name directly before a company form such as 株式会社 or (株). A kanji word that ends in a school, qualification or award suffix (`NAME_SUFFIXES` in the script) | the source contains it |

An item present in the original text or the memo passes. A figure absent from both is ERROR. A word or a name absent from both is WARN when the target material has it and ERROR otherwise. Each item is reported once, with the line of its first occurrence, and an ERROR on a figure shows the forms in which the user's text writes that value. An empty original text or an empty rewritten text is ERROR, and so is a file that cannot be read.

The script compares each item as written. A katakana compound joined from two words of the original, a name joined to a kanji word beside it, and a figure with a different or an added counter are reported. The fix is to write the item in the user's form.

## Scripts

| Script | Use |
|---|---|
| `scripts/validate_document.py` | `{rewritten} --original {original} [--memo {memo}] [--target {file} ...] [--json]`. Exit 0 PASS (WARN only counts as PASS), 1 FAIL |

## References

| File | Holds | Read at |
|---|---|---|
| `references/posting-check-format.md` | `posting-check.json` and the fields read here | Step 2 |
| `references/procedure-posting-check.md` | The posting check, run first when the posting has none | Step 2 |
| `references/procedure-company-research.md` | The layout of a research run and its report | Step 2 |
| `{SKILL_DIR}/references/pii-boundary.md` | That `documents/` stays in the main session | Every step |
| `{SKILL_DIR}/references/question-protocol.md` | One question per AskUserQuestion call and the check before asking | Steps 1 and 2 |
