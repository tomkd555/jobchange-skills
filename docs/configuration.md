# Configuration file

In the job-change-support skill, where the user's data is stored is decided solely by the configuration file. There is no default location. Until the configuration is settled, the skill runs none of its procedures.

There are two reasons for not deciding the location implicitly. First, the user's data includes personal information such as the conditions they want, the postings they consider and the decisions they make, and where it is stored should be the user's own decision. Second, if the skill body's own directory were used as a default write location, the location of personal information would shift every time the skill is updated or reinstalled.

## Search order

The following locations are searched in order, and the first one found is used.

| Order | Location | Purpose |
|---|---|---|
| 1 | The file pointed to by the environment variable `JOB_CHANGE_CONFIG` | Temporary switching, CI |
| 2 | The first `.job-change/config.json` found by walking up from the current directory | For separating configuration per project or per repository |
| 3 | `~/.job-change/config.json` | Ordinary use |

If the file pointed to by `JOB_CHANGE_CONFIG` does not exist, that setting is ignored and the search continues from 2 onward.

## Content

```json
{
  "schema_version": "1.0",
  "data_root": "/absolute/path/to/job-change-data",
  "private_dir": "career-private",
  "companies_dir": "companies",
  "job_search_dir": "job-search",
  "python": "python"
}
```

| Key | Required | Default | Content |
|---|---|---|---|
| `schema_version` | Optional | `"1.0"` | The version of the configuration file |
| `data_root` | **Required** | None | The directory that holds the user's data. Written as an absolute path. A leading `~` expands to the home directory |
| `private_dir` | Optional | `career-private` | The name of the directory holding personal information. Written as a simple name directly under `data_root` (it cannot contain a path separator) |
| `companies_dir` | Optional | `companies` | The name of the directory holding per-company deliverables |
| `job_search_dir` | Optional | `job-search` | The name of the directory holding job-search results |
| `python` | Optional | `python` | The command the skill uses to run its scripts, as `--show` returns it. `python3` or an absolute path can also be given |

## Directory structure

```
{data_root}/
├─ career-private/          ← Personal information. Not passed to any agent with web tools
│   ├─ wishes.json           ← The condition sheet and work values
│   ├─ company_index.json
│   ├─ matches/{posting id}.json
│   ├─ decisions/{decision id}.json
│   ├─ documents/{posting id}/  ← The original, the memo and the rewritten text of each application document section
│   ├─ career/sources/, career/map.json  ← The 履歴書 and 職務経歴書 the user handed over, the chronology, the user's memo about their work (memo.md) and the career map built from them
│   ├─ episodes/candidates.md, {episode id}.json, {episode id}.answers.md  ← The candidates for episodes, the STAR record of each episode and the user's answers
│   ├─ talks/{posting id}/      ← The criteria of one posting, the episode chosen for each and the notes
│   └─ interview/common/, interview/{posting id}/  ← The memo, the answer record and the spoken script of each answer to an interview question, and the story file (story.json)
├─ companies/{company slug}/postings/{posting id}/posting-check.json  ← Per-posting deliverables (non-personal information)
├─ companies/{company slug}/research/{YYYYMMDD}/  ← The files of one company research run (non-personal information)
├─ job-search/{YYYYMMDD}-{slug}/job_search_results.json
└─ export/flat.csv           ← export_flat.py writes every value here on request
```

`career-private/` is placed outside `companies/` to isolate personal information from the tree that an agent with web-sending capability works in. Renaming `private_dir` preserves this isolation.

## Creating the configuration

If no configuration exists the first time the user launches it, the skill asks where to place the data. To create it by hand, run the following.

```bash
python <installation location of the skills>/job-change-support/scripts/jc_config.py --init --data-root /absolute/path/to/job-change-data
```

If a configuration file already exists, it is not overwritten, and the exit code is 1.

## Checking the configuration

```bash
python <installation location of the skills>/job-change-support/scripts/jc_config.py --show
```

This outputs, as JSON, the configuration settled by the search order and the absolute path for each data item. The exit code is 0 on success, 1 if a configuration was found but its content is invalid, and 2 if unconfigured.

When only an individual path is needed, use `--path` with one of these keys:

- `data_root`, `private`, `companies`, `job_search`
- `wishes`, `company_index`
- `matches`, `decisions`, `documents`, `career`, `episodes`, `talks`, `interview`

```bash
python .../jc_config.py --path wishes
```

These options do not create a directory. Each directory is created by the individual skill at the point it writes a deliverable.

## How paths are written in skill text

Each SKILL.md and reference document writes data paths in the form `{DATA_ROOT}/career-private/wishes.json`. `{DATA_ROOT}` is read as the `data_root` returned by `jc_config.py --show`. When the directory names have been changed from their defaults, use the `paths` returned by `--show`.

The placeholder `{SKILL_DIR}` refers to the `job-change-support` directory itself.
