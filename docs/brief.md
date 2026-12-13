# Brief

What this harness is for, what it stands on, and what is still open. v2 (2026-12-07) merged the brief, context, sources and open questions of v1.2.4 into this page; decisions themselves are in `docs/design.md`.

## Goal

The AI harness of ArguMaxima, Max's hub of CV/ML modules for synthetic and real data: one git with the orchestrator and every module's harness, the project a second git inside it [Max, 2026-12-06]. The harness is the lever: rules, settings, skills, templates and checks. The project itself (code, experiments, data) is built by the sessions that work in it, never here.

## Why

Max works daily in a module, in plain Claude Code: the cheap tier, which works alone. Work that outgrows one module (design, a review of the whole, cross-module context, heavy analysis) goes to the orchestrator: a Claude project with local threads, the expensive tier, used rarely [Max, 2026-12-05]. The harness is upgraded from a tag without touching the project's results.

v2, asked by Max on 2026-12-07: the same capabilities with fewer moving parts, the way Claude Code is designed to be used, stable for about six months.

## For whom

Max only, for his own CV/ML learning and work (hub principle 9). A public version is a later, separate task.

## What success looks like

- A module session loads only what it needs: the root and module `CLAUDE.md`, shared skills on demand, nothing of the orchestrator.
- A session cannot change the harness or the wiki, and can write and commit its own records.
- The orchestrator plans with Max and briefs threads that run without its chat; results come back through files.
- One working copy; harness and project upgrade apart.
- `check.sh` proves the above on Max's PC in one run.

## Environment

- Max's PC runs NixOS; the daily CV environment is a distrobox GPU container (`docs/environment.md`). Containers are run by Max only.
- Threads of the Claude project run on Max's PC through Remote Control, in auto mode, without project memory [doc: code.claude.com/docs/en/claude-projects, 2026-12-05].
- Shell commands run in Claude Code's OS sandbox (bubblewrap on Linux) [doc: code.claude.com/docs/en/sandboxing, 2026-12-07].

## Sources

A newer statement by Max beats an older one; a measurement beats a record; approaches come from old files, facts about products are rechecked.

| Source | Date | What it gave |
|---|---|---|
| Max's answers in the hub project chat | 2026-12-05 to 07 | two gits, tiers, module threads, the three v2 decisions |
| ArguMaxima before the split, Max's folder | 2026-12-04 | root and module `CLAUDE.md` split, `kb-lookup`, tested by Max |
| cv-core 0.2.4, hub `library/cv-core` | 2026-12-06 | roles, tiers, passport, experiments, debts, notebooks, records, threats T1 to T16 |
| argumaxima v1.2.4 and its measurement log | 2026-12-06 | orchestrator, `cv-lab`, threats O1 to O16, measurements M1 to M4, smoke runs |
| Claude Code docs: memory, skills, settings, permissions, sandboxing, hooks, large codebases | checked 2026-12-07 | what loads from parent folders, what does not, how denies merge |
| Anthropic, "Effective harnesses for long-running agents" | 2025-11 | a progress file and git as memory between sessions [doc: anthropic.com/engineering/effective-harnesses-for-long-running-agents] |
| Karpathy: LLM Wiki gist, "A Recipe for Training Neural Networks" | 2026-04, 2019-04 | the wiki pattern; the experiment checklist |

## Open questions

| # | Question | What closes it |
|---|---|---|
| 1 | Does Max want a subagent for raw collection in root threads | the sign in `docs/harness.md`, "Postponed" |
| 2 | A real thread started from the Claude project | Max's first orchestrator task |
| 3 | The `paper` profile thresholds (3 seeds, 95% interval, 20 samples) | the first `paper` experiment |
