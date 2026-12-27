# Scripts copied from research-team

The scripts in this directory come from research-team
(https://github.com/tomkd555/research-skill, `plugins/research-team/skills/research-team/scripts/`,
commit 2d3a84d), except `verify_claims.py`, which was written for this skill. `screen_claims.py`,
`select_claims.py`, `apply_verdicts.py` and the literature-review scripts were left out. The
company research procedure has neither a screening wave nor an academic route, and
`verify_claims.py` does its verification step.

| File | Changes |
|---|---|
| `check.py` | The grade enumeration is `A`, `B`, `C`, `D` (this skill's `references/evidence-grading.md`). An item with `paper` set is rejected. The `paper_search` import and the abstract check are removed. The lint of quotes, numbers, dates, `cluster` and lone surrogates is stricter. Context is found for every accepted quote. Bracketed run paths, a BOM and other encodings are handled. Messages refer to this skill's files |
| `citation_verifier.py` | Only public `http` and `https` addresses are fetched. This includes redirects. Non-ASCII URLs are encoded. Bad URLs and charsets do not raise. Trailing HTML text is kept and `hr`, `option`, `sup` separate text. `read_text` is added |
| `fetch_page.py` | local files are read only from the company folder; decompression and DOCX members are capped and a cut or unreadable part is stated; readable PDF pages are kept; numbers keep their units on one line; local text is decoded like a page; batch and output errors and messages fixed |
| `report_check.py` | A marker after an abbreviation ends the sentence. Bad search-log rows are skipped. A BOM, other encodings, bracketed run paths and failed items with missing fields are handled. The docstring refers to this skill's steps |
| `triage_sources.py` | a malformed URL gets empty values; BOM and encoding errors handled; UTF-8 output; no candidates exits 1; `--official-domain` gives the URLs of a company's own domain the grade hint A and keeps all of them; docstring names this skill's files |
| `verify_claims.py` | written for this skill, with no upstream copy |

To update the copies, copy the files again and re-apply the changes the table lists.

MIT License

Copyright (c) 2026 tomkd555

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
