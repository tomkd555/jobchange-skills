# The canonical definition of the personal information boundary (pii-boundary)

This is the canonical definition of the boundary that keeps the user's personal information from reaching a role that has a means of sending data to the web. Every procedure of the skill refers to this file.

| Referrer | What it is used for |
|---|---|
| Job search (`procedure-job-search.md`) | What the anonymised condition sheet may hold; what the searcher agent may read |
| Posting check (`procedure-posting-check.md`) | What the researcher agent may receive; where the match record is written |
| Company research (`procedure-company-research.md`) | What the lead and the collectors may receive, and that every file in the run directory under `companies/` is free of personal information |
| Decision (`procedure-decision.md`) | Confirms that the comparison runs in the main session with no agent |
| Application documents (`procedure-documents.md`) | Confirms that the rewrite runs in the main session with no agent, and that `documents/` holds the user's own text |
| Episodes (`procedure-episode-organize.md`, `procedure-episode-deep-dive.md`, `procedure-episodes.md`) | Confirms that the two episode interviews, the notes, the question table and the mock interview run in the main session with no agent. It also confirms that `career/`, `episodes/` and `talks/` hold the user's own words, and that the company's interview questions come from the research run under `companies/` |
| Interview preparation and answer scripts (`procedure-interview-prep.md`, `procedure-interview-scripts.md`) | Confirms that the memo, the answer record and the script are written in the main session with no agent, and that `interview/` holds the user's own words. The words about a company in a script come from the posting check and the research run under `companies/` |

The enumeration of targets, the exceptions and the permission for each role live here alone. The role prompts (`agents/*.md` and `skills/*/references/roles/*.md`) repeat the substance of the principle verbatim, because a role prompt travels alone to a sub-agent that may not open this file. When this file changes, update every role prompt in the same change.

## Boundary principle

Treat the following as personal information, and never use any of it for external transmission of any kind, including search queries, fetches and external API calls.

### What the skills never record

The user's current salary is never asked for. The procedures keep it out of the files they create. The user's own text is the exception. The name of the user's current employer is part of the user's career. It is written in the files under `career-private/` wherever the user's documents state it. This includes the answer scripts. Both can appear in application text the user wrote. They can also appear in the answers the user gives in the episode interviews and in the memos the user writes for the answer scripts. They are stored as given under `documents/`, under `episodes/` and `talks/` and under `interview/`. They can also appear in the 履歴書 and the 職務経歴書 that the user hands over for the episode interview. The same is true of the memo about their work that the user hands over for it. These files are stored as given under `career/sources/`. `career/map.json` quotes those files word for word and holds what they state. The main session alone reads them there.

### Files under career-private/

Everything under `{DATA_ROOT}/career-private/` is personal information, both its path and its content.

| File | Why it is personal information |
|---|---|
| `wishes.json` | The user's conditions and work values, their history and the decisions they fed |
| `company_index.json` | The list of companies the user considers reveals the user's preferences |
| `matches/{posting id}.json` | Which conditions a posting meets, fails or leaves unknown for this user |
| `decisions/{decision id}.json` | It holds the candidates compared and the terms of an offer as the user states them. It also holds the weights, the chosen option and the follow-up |
| `documents/{posting id}/` | The user's own application text, the memo of the request and the rewritten text, which state the user's career |
| `career/sources/`, `career/map.json` | The user's 履歴書, 職務経歴書 and chronology, the standing memo `career/sources/memo.md`, and the career map built from them. All state the user's career |
| `episodes/candidates.md`, `episodes/{episode id}.answers.md`, `episodes/{episode id}.json` | The inventory of the user's work, the user's answers of the episode interviews and their STAR record. All state the user's career |
| `talks/{posting id}/` | The criteria of a posting the user prepares for plus the episodes chosen for them and the notes built from those episodes. The question table that links the company's interview questions to those episodes, and the mock interviews with the user's spoken answers |
| `interview/common/`, `interview/{posting id}/` | The user's memos for the answers to interview questions, the answer records and the scripts. The story file of a scope lies in the same folders. They state the user's career, the reasons for the job change, the terms the user wishes for and the user's view of an employer |
| Older files from version 1.x (`profile.json`, `axis.json`, `profile_interview_notes.md`, files directly under `documents/`) | The career record and the interview notes; left in place, never read by this version |

A derived value stays inside the boundary of its source. A match result is derived from the conditions and is personal information even though the posting check it was derived from is not.

### Files outside career-private/

`companies/{company slug}/postings/{posting id}/posting-check.json`, `companies/{company slug}/research/{YYYYMMDD}/` and `job-search/{search id}/job_search_results.json` hold facts about postings and companies. The roles with web tools write there and read there. The research run's brief names the company, the legal entity and the job title, and no condition of the user. A `companies/{company slug}/documents/` folder left by version 1.x holds application documents with career facts. It is left in place, and no role of this version opens it. Two fields in the search result are written by the main session and are about the user: `must_match` (the match against the required conditions, which the searcher also writes from the anonymised sheet) and `considering` (the user's mark). Both are allowed outside `career-private/` because the anonymised sheet is the one exception below, and a mark on a posting identifies nobody.

## The exception: the anonymised condition sheet

The job search passes the searcher agent an anonymised copy of the active conditions, one element per condition with `condition_id`, `kind`, `text` and `level`. The sheet may hold:

- the occupation, the industry, the employment type
- the work location at the level of a prefecture or municipality, plus any rail line or station the user wrote in their own words
- the remote arrangement
- the floor of the desired salary
- for `similar_better`, the baseline posting's published values (these come from a posting check, which holds no personal information)
- the text of a work value or free condition, as the user wrote it

The sheet never holds: the current salary, the current employer, the user's name, the `how_to_judge` sentences, the `history`, the `used_in` list, or the path of `wishes.json`. This range of information alone cannot identify the individual. The job search is the one procedure that uses this exception.

The posting researcher receives no part of the sheet. It receives the company name as the posting spells it and the posting URL or text, which are public.

## Permission by role

Whether a role may read under `career-private/` is decided by whether that role has a means of sending data to the web (WebSearch, WebFetch). Each role's `tools` is fixed in the frontmatter of `agents/*.md`.

| Role | Means of sending data to the web | Reading under `career-private/` |
|---|---|---|
| `job-change-job-searcher` | Yes (WebSearch, WebFetch) | Never. Does not open a file there even when given the path. Reads no other search's directory and never the main session's `partial-chrome` file |
| `job-change-posting-researcher` | Yes (WebSearch, WebFetch) | Never. Does not open a file there even when given the path. Reads no `job-search/` file and no other posting's directory |
| `job-change-research-lead` | Yes (WebSearch, WebFetch, and `fetch_page.py` through Bash) | Never. Does not open a file there even when given the path. Reads the posting checks and the research run of its own company only |
| `job-change-company-collector` and the five dedicated collectors (`job-change-company-profile-collector`, `job-change-company-work-collector`, `job-change-company-pay-collector`, `job-change-company-risk-collector`, `job-change-company-interview-collector`) | Yes (WebSearch, WebFetch) | Never. Does not open a file there even when given the path. Reads the posting checks and the research run of its own company only |
| The main session. It runs the decision procedure and the application document procedure and the interview preparation with its four procedures (the two episode interviews, the answer scripts and the preparation for one posting) and the matching step of the posting check and the intake of the company research (the intake resolves the company slug) | Holds web tools but uses none while doing this work | May read and write |

Adding one web tool to a role is enough to make that role unable to receive personal information. When a role's `tools` changes, update this table and the role prompt in the same change.

The main session reads pages in the user's Chrome (しょくばらぼ, Indeed, Green, pages WebFetch cannot open). It does so with the company name or the search conditions only; it never types a personal detail into a web form while doing so.

On a harness that cannot launch a sub-agent (Codex), the main body reads the role prompt and takes on the role itself. While it works as a role with web tools, it does not open `career-private/`; while it works as the main session, it does not use web search or fetch on personal information.

## What a machine can check

No mechanical lint for leaked personal information remains in this version: the two items it used to detect (the current employer's name and the current salary) are recorded in no file the skill builds outside `career-private/`, where the user's own text and the career map quoted from it may hold them. The protection still rests on what is passed before any material leaves the main session. A validator PASS is no evidence that the boundary was honoured.
