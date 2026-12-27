# Installing on Claude Code

## Installing as a plugin (recommended)

The repository root is itself a plugin, and also a marketplace. These commands deploy 1 skill and 9 agents.

```
/plugin marketplace add <this repository's URL or local path>
/plugin install job-change@job-change-skills
```

If you have cloned it locally, pass that path in place of the URL.

```
/plugin marketplace add C:/path/to/jobchange_Skills
/plugin install job-change@job-change-skills
```

After installation, confirm with `/plugin` that `job-change` is enabled. The skill can be checked with `/help` or by slash-command completion (type `/job-change-`).

Update with the following command.

```
/plugin marketplace update job-change-skills
```

## Installing by hand

Without using the plugin mechanism, place the files as follows.

| What to place | Where to place it |
|---|---|
| The `skills/job-change-support` directory | `~/.claude/skills/` |
| The 9 `agents/job-change-*.md` files | `~/.claude/agents/` |

To scope this per project, place them under `<project>/.claude/`, which takes `~/.claude/`'s place for that project.

A symbolic link works in place of copying. Claude Code follows a symbolic link placed at `~/.claude/skills/<name>`.

```powershell
# Windows (requires administrator privileges or developer mode)
New-Item -ItemType SymbolicLink -Path "$HOME\.claude\skills\job-change-support" -Target "C:\path\to\jobchange_Skills\skills\job-change-support"
```

```bash
# macOS / Linux
ln -s /path/to/jobchange_Skills/skills/job-change-support ~/.claude/skills/job-change-support
```

## Initial configuration

Where the user's data is stored is decided solely by the configuration file. There is no default location.

After installation, saying 「転職の準備をしたい」 ("I want to prepare for a job change") or running `/job-change-support` has the skill check whether a configuration exists. If not, the skill asks where to place the data; choose from the offered options or answer with any absolute path. Because this location will store personal information (the conditions the user wants, the postings they consider, their decisions), choose a local directory outside any sync or sharing scope.

To create the configuration without waiting for the dialogue, run the following.

```bash
python ~/.claude/skills/job-change-support/scripts/jc_config.py --init --data-root /absolute/path/to/job-change-data
```

When installed as a plugin, the skill's actual files live at the plugin's installation location. The path can be checked in `/plugin`'s detail view.

Check the configuration as follows.

```bash
python <installation location of the skills>/job-change-support/scripts/jc_config.py --show
```

If exit code 0 is returned along with output showing `data_root` and the absolute path for each data item, the installation is complete. The configuration specification is in [configuration.md](configuration.md).

## Verifying it works

1. Run `/job-change-support` and confirm that the skill passes the configuration gate (if unconfigured, that the dialogue starts).
2. Say 「リモート中心、年収 600 万円以上の求人を探したい」 and confirm that the job search procedure runs, that at most two questions follow, and that `{data_root}/career-private/wishes.json` is created and `validate_wishes.py` PASSes.
3. Pick one posting from the result and say 「この求人を調べて」; confirm that the posting check writes `companies/{slug}/postings/{posting id}/posting-check.json` and `career-private/matches/{posting id}.json`.
4. Say 「{会社名}を調べて」 with a company name of your own and confirm that the company research starts without a question. The lead agent launches the five dedicated collectors in one message. `companies/{slug}/research/{YYYYMMDD}/collect/` receives `SQ1_web.jsonl` to `SQ4_web.jsonl` and `SQ6_web.jsonl`. The run ends with `report.ja.md` in the run directory.
5. With two posting checks, say 「2 社で迷っている」 and confirm that the decision procedure writes `career-private/decisions/{decision id}.json`.
6. Paste a 自己PR of your own and say 「この求人に合わせて自己PRを書き換えて」; confirm that the application document procedure writes the original, the memo and the rewritten text under `career-private/documents/{posting id}/` and that `validate_document.py` PASSes.
7. Say 「エピソードを整理したい」, and hand over a 職務経歴書 (a `.docx` file or pasted text). List what you did in one of its jobs, one line each. Then give the account of the line that the skill takes up first. Enter 「中断」 when the skill goes on to the next line. Confirm that the episode organisation writes `career-private/career/map.json`, `career-private/episodes/candidates.md`, `career-private/episodes/e001.answers.md` and `career-private/episodes/e001.json`. Confirm that `validate_episode.py` PASSes.
8. Say 「e001 を深掘りして」, choose the decisive action and answer the first round. Confirm that the episode deep dive adds the answers to `e001.answers.md`, that `deep_dive.rounds` of `e001.json` holds `focus`, and that `episode_status.py` shows 深掘り 1/4 for the episode.

9. Say 「転職理由の答えを作りたい」 and write three or four bullet points of your own. Confirm that the answer scripts list the elements the memo lacks, ask for them, and write `career-private/interview/common/{question id}.memo.md`, `.json` and `.md`. Confirm that the script is in spoken Japanese, that `validate_script.py` PASSes and that `interview_status.py` lists the answer.
10. Say 「面接準備をしたい」 and confirm that the interview preparation shows one table of what is prepared (documents, episodes, scripts, postings) and asks where to start.

## Common pitfalls

- **Python cannot be found.** The skill runs its scripts with the `python` value of the configuration file, which is `python` by default. In an environment where only `python3` works, set that value to `python3`.
- **A skill does not appear in the list.** If a new skill directory was created during a running session, restarting Claude Code is required. A change to `SKILL.md` inside an existing directory takes effect without a restart.
- **An agent cannot be found.** Check whether `agents/` was left unplaced. When installed as a plugin, it is placed automatically. The work can proceed even without the agents. The section "Harness without sub-agents" of `SKILL.md` lets it run with the skill body alone.
