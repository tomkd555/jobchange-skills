# Canonical role execution reference (role-execution)

The canonical reference defining the per-harness execution procedure for delegating work to a dedicated role, and the judgment on how many agents to launch. Each procedure's "Role execution and model" section refers to this file.

The content of a role itself (the role prompt) is in `references/roles/`, and which task is delegated to which role is in each `procedure-*.md`. This file covers only how a role is run, and is not duplicated into the files that refer to it.

## A harness that can launch sub-agents (Claude Code)

As each Step describes, launch the agent named in the procedure's table with the Agent tool and hand it the instruction. The agent definitions are in the repository's `agents/`, as copies of `references/roles/`.

Under a plugin install the agent type has the prefix `job-change:`, as in `job-change:job-change-research-lead`. Under a manual install the bare name is the type. Use the form the Agent tool lists.

The company research hands its run to the lead agent `job-change-research-lead`, and the lead launches the collectors. A lead whose tools lack the Agent tool returns `{"error": "the Agent tool is unavailable"}`. The main session then runs the steps and launches the collectors directly.

## A harness that cannot launch sub-agents (Codex and others)

Read each Step's "launch the agent" as "read the role prompt and execute as that role yourself." The procedure is as follows.

1. Read the role prompt named in the table Role execution and model of the procedure.
2. Treat the items in the Step's instruction as instructions to yourself, exactly as written.
3. Follow the section Inputs it may handle of the role prompt. Web search and fetch stay unused during work as a role whose prompt is written without web-transmission means.
4. The deliverable's format, its validation, and the pass/fail gate are identical regardless of the harness.

## How many agents to launch

Delegation has a cost even for a small piece of work. When one role is enough, launch only one. The same work is never doubled up across more than one role. Never launch an agent to check a deliverable you built yourself with the context that built it. Having the author reread it in their own context only brings that context into the judgment. The validation script handles checking the format and the rules.

Every check of a deliverable is a script. The validators check the format, and `scripts/research_team/verify_claims.py` compares each sentence of a company research report with the passages it cites. The main session reads the source URL of a value that looks doubtful.
