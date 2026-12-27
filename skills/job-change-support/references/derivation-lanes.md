# Derivation lanes (derivation-lanes)

This is the canonical definition of the lanes that derive the search, in a track separate from the primary set (the user's specified conditions), toward improving conditions and toward widening scope. It is referenced by `procedure-job-search.md`'s Step 1 (choosing lanes), Step 2 (executing the search), Step 5 (delivery), and the searcher agent's (job-change-job-searcher's) role prompt. The specification for the deliverable-side records (`derivations`, `results[].lane`, `search_log[].lane`) is in `job-search-format.md`. The canonical list of biases and their checking questions is in `bias-checklist.md`.

## Position

- The primary set (`primary`) is the user's specified conditions, run as twelve queries just as given. A lane is a search added on top of the primary set, and never replaces it. The primary set's query count is never cut down to feed a lane (the grounds are in "Derivation lanes are never traded against the primary set" in `search-methods.md`).
- Lanes are used in both fuzzy and similar_better. In similar_better, each lane's `salary_min` is kept at or above the baseline posting's floor.
- `salary_min` is never lowered in any lane. The salary floor is the minimum amount the user decides on, and it is a condition.
- A lane's queries are capped at three. Even selecting all ten lanes adds at most thirty queries.
- A `must` condition is never dropped by any lane. The conditions a lane moves are limited to `want` conditions, and conditions a lane moves in the improving direction.
- Lanes are optional. The default run is the primary set alone; the main session offers lanes only when the user asks for a wider search, and passes at most three.

## Lane list

| `lane` | Purpose | Condition moved | How to build the queries (up to 3) | Mode | Corresponding bias (`bias-checklist.md`) |
|---|---|---|---|---|---|
| `adjacent_role` | Target another occupation whose duties overlap | Replace `roles` with an adjacent occupation (the "Adjacent occupation" column of the synonym table in `query-catalog.md`) | Two adjacent occupations × the first-choice region. Add one more query if there is a third adjacent occupation | fuzzy, similar_better | Fixation on the occupation name |
| `industry_widen` | Remove the industry specification | Set `industries` to `null`. Replace it with a close industry if one exists | Main occupation × the first-choice region × no industry. One query each for up to two close industries | fuzzy, similar_better (not used when the reference posting's industry is a required condition) | Fixation on the industry |
| `seniority_shift` | Shift the seniority level | Move the title in `roles` one level up and one level down (`query-catalog.md`'s "Seniority level") | One query one level up, one query one level down | fuzzy, similar_better | Fixation on the job title |
| `remote_widen` | Widen the remote-work phrasing | Broaden `remote_policy`'s phrasing (`query-catalog.md`'s "Expressions of remote work") | One or two queries with the broadened phrasing | fuzzy, similar_better. Not used when the primary set has no remote-work condition | Fixation on full remote work |
| `region_widen` | Widen beyond the primary set's next two regions | Set `location` to an adjacent prefecture, or to 「全国＋フルリモート」 (nationwide plus full remote) | Up to two queries for adjacent prefectures, one query for nationwide plus full remote | fuzzy, similar_better. Only when `location` exists | The work-location assumption |
| `better_salary` | Raise the salary floor | Raise `salary_min`. The raise is whichever is larger of the primary set's floor plus 1 million yen, or the primary set's floor times 1.15 (rounded up to the nearest 500,000 yen). In similar_better, this starts from the reference posting's floor | One query with the original occupation × the first-choice region × the new floor, one with the strongest paraphrase × the same, one adding remote work | fuzzy, similar_better. Only when `salary_min` exists | Anchoring to the current salary (only the question is posed; the floor is moved only in the raising direction) |
| `better_holidays` | Increase annual holidays | Add `annual_holidays_min: 120` | One query for 「年間休日120日以上」, one for 「完全週休2日 土日祝」, one for both | fuzzy, similar_better | No corresponding bias (a lane that improves conditions) |
| `better_workstyle` | Reduce overtime and widen discretion over work style | Add `overtime_max: 20`, 「フレックス」, and 「固定残業なし」 | One query for 「残業20時間以内」, one for 「フレックスタイム」, one for 「固定残業代なし」 | fuzzy, similar_better | No corresponding bias (a lane that improves conditions) |
| `company_type` | Change the company type | Place 「外資系」 (foreign-affiliated), 「スタートアップ」 (startup) and 「上場」 (listed) respectively into `other` | One query per type | fuzzy, similar_better | Bias toward large, well-known companies (both a bias favoring large companies and a bias avoiding them) |
| `direct_careers` | Use a company's own careers page as the entry point | Route the search through company-page-family sites | One query each for `site:hrmos.co/pages {職種}`・`site:herp.careers {職種}`・`site:findy-code.io/companies {職種}`. Never guess the company slug (family C in `query-catalog.md`) | fuzzy, similar_better | Dependence on agent recommendations (a bias toward what job-listing sites carry) |

The count (three queries each) and the salary raise are operational conventions set without measurement. The limitations are in "Research limitations and evidence gaps" in `search-methods.md`.

## How to choose

Step 2 of the job search procedure confirms lanes in three AskUserQuestion calls (`references/question-protocol.md`). Each call holds one single-select question. It offers the lanes of one group and 「この群からは追加しない」. The user picks one lane per group. These calls therefore yield at most three lanes, and the cap needs no further question.

| Call | Header | Options |
|---|---|---|
| 1 | 条件の改善 | `better_salary`, `better_holidays`, `better_workstyle`, 追加しない |
| 2 | 範囲の拡大 | `adjacent_role`, `industry_widen`, `seniority_shift`, 追加しない |
| 3 | 地域・入口・会社 | `region_widen`, `direct_careers`, `company_type`, 追加しない |

The calls are made only when the user asks for a wider search. Add the cost (the number of additional queries) to each option's description. Before each call, drop a lane whose condition the table above marks "not used" for this sheet; when a group keeps no lane, skip its call and say so. The lanes chosen are passed to the searcher.

## Recording

- Write one element of `derivations` for each lane run: `lane`, the key names of the moved conditions in `changed_conditions`, and the reason in `rationale`.
- Record each lane query in `search_log` with `lane` set to the lane name.
- For a posting adopted from a lane, set `results[].lane` to the lane name.

## How results are handled

- A derived posting gets the same `legal_check` and `must_match` as a primary-set posting. The match never depends on how a posting was found.
- In the reply, derived postings sit below the primary set under their lane name. They are never presented above a primary-set posting.
- Write in a derived posting's `match_notes` which lane and which condition produced it (such as 「better_salary: 下限を 700 万円に上げて検索」).
