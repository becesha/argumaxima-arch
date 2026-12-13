# Design

Every decision that shapes this harness, in short: what, why, what was rejected. v2 (2026-12-07) merged the 13 ADRs of cv-core and the 2 of argumaxima into this page. Their full texts stay in history: hub `library/cv-core` at tag `v0.2.4` (`docs/decisions/`), and this repository at tag `v1.2.4`. Decided by Max unless marked otherwise.

## Layout

**Two repositories, one working copy.** Git 1 is the whole harness: orchestrator and every module's harness. Git 2 is the whole project, cloned into `project/` and git-ignored by git 1; module records live in `project/modules/<id>/`. Upgrading the harness (`git fetch upstream --tags`, `git merge vN`) never touches results, and every record names the harness version. One working copy, so the orchestrator and module sessions see the same files. Rejected: the project outside the harness by reference; one harness git per module; several projects in `projects/<name>/`. (argumaxima 0001, cv-core 0013, hub ADR 0007.)

**One home for shared rules, v2.** Rules for every session are in the root `CLAUDE.md`, which loads in every module session as a parent. Shared skills and the notebook hook live once in the root `.claude/`: skills are found from a module folder because Claude Code searches every parent up to the repository root, and the docs recommend exactly this for shared skills [doc: code.claude.com/docs/en/skills, large-codebases, 2026-12-07]. Module settings stay full files, since project settings are never inherited [doc: settings, 2026-12-07]. Secret-file read denies live once in Max's user settings (`docs/user-settings.json`), since deny lists merge across scopes and a deny anywhere wins [doc: settings, permissions, 2026-12-07]. Replaces: cv-core as a separate repository pinned into `core/`, with skills copied into each module (cv-core 0012) and a drift check (O15). **Skills by scope (v2.0.1).** A skill is visible where it lives: user scope for every project, `.claude/skills/` for one [doc: code.claude.com/docs/en/skills, 2026-12-07]. So the harness keeps its five skills at its root and expects Max's user scope to hold only skills used everywhere; bundled skills are the platform and stay. Rejected: hiding skills with `disableBundledSkills`, `syncClaudeAiSkills` or `skillOverrides` (Max, 2026-12-07: a crutch, the fix belongs at the source). `check.sh` detects a foreign skill with the harness's triggers. Rejected in v2: a local plugin (it cannot carry `CLAUDE.md` or permissions, needs an install step and trust, and has open cache bugs); sign to revisit: a project outside ArguMaxima needs these skills.

**Orchestrator rules outside `CLAUDE.md`.** The orchestrator is the main chat of a Claude project; its rules are the project instructions (`orchestrator/instructions.md`), so daily module sessions never load them. (argumaxima 0001, 0002.)

## Work

**Tiers and the file bridge.** Modules are the cheap daily tier and work alone; the orchestrator is the expensive tier, used rarely. They talk only through files: a plan file goes into `plans/`, records and `## Escalations` in `STATE.md` come back, the passport says what a module owns. One writer per module at a time. (cv-core 0002, 0003; argumaxima 0002.)

**Threads are local.** Cloud threads ignore deny rules and hooks [doc: code.claude.com/docs/en/claude-projects, 2026-12-06]. Thread types: research, review, build, learn. No subagents; sign to add one: the same raw collection is briefed three times.

**Passport.** `PASSPORT.md` per module: responsible for, not responsible for, owns, inputs, outputs, link to `STATE.md`. State lives in `STATE.md`, not in the passport (Claude changed Max's draft D4). (cv-core 0004.)

**Experiments.** Exploration, experimental mode, fundamental check, then synthesis; a child experiment runs the same cycle nested, answers on validation, and only the top-level fundamental check touches the test, logged in the dataset card. Profiles `sketch`, `standard`, `paper`; the `paper` thresholds (3 seeds, a 95% interval, no conclusion under 20 samples) are Claude's starting values, contested, and a skipped requirement is a line in `PLAN.md`, "Profile deviations". The Karpathy recipe is the checklist. Procedure: skill `experiment`. (cv-core 0006.)

**Debts.** One file per debt; states open, met, proposed, closed, plus dropped (added by Claude to Max's four); an `until:` line defers one. Only Max closes or drops; a closed debt becomes a raw packet for the wiki. Procedure: skill `debts`. (cv-core 0007.)

**Wiki, home of terms.** Max's wiki is read only from every session; a module keeps `docs/wiki-buffer.md` of items not yet moved; lookup is on demand through `kb-lookup`, never a list loaded at start. (cv-core 0008.) Karpathy's LLM Wiki pattern matches: raw sources only read, the wiki curated, the schema in a `CLAUDE.md` [community: gist.github.com/karpathy/442a6bf555914893e9891c11519de94f, 2026-04-04].

**Notebooks.** Paired `ipynb,py:percent`; Claude edits only the `.py`; `max-conclusion` cells stay Max's. The hook blocks file-tool writes to `.ipynb` and any change to a non-empty Max block, and fails closed. Who writes the code is asked at every task start. Procedure: skill `notebooks`. (cv-core 0009.)

**Environment.** Max's existing GPU container is the daily environment; its lock file is the contract; seeds, data manifests, `config.yaml` and `ENV.md` always; a Containerfile is postponed. Details: `docs/environment.md`. (cv-core 0010, rewritten after the measurements of 2026-12-06.)

**Records.** The experiment folder is the unit (`PLAN.md`, `PREREG.md`, `config.yaml`, `ENV.md`, `results/`, `REPORT.md`, two notebooks, `children/`); one journal entry per project commit; dataset and model cards in Hugging Face compatible YAML; every item of the NeurIPS checklist, Model Cards, Datasheets, Papers with Code and Kaggle maps to a field (`docs/records.md`). (cv-core 0011.)

**Personal first.** Built for Max only (hub principle 9). Personal paths live in git-ignored `CLAUDE.local.md` and `settings.local.json`; tracked files use placeholders; a public version would be adapted later from synthetic examples and a fresh history. (cv-core 0005.)

## Where the v1 rules went

Checked rule by rule against `git show v1.2.4:<file>` on 2026-12-07. Nothing was dropped except what the table says.

| v1.2.4 source | Home in v2 |
|---|---|
| `core/CORE.md`: roles, start question, code modes, understanding, debugging, escalation | root `CLAUDE.md`, "How Max works" |
| `CORE.md`: experiment invariants, weights and datasets, a number in a README needs its record | `modules/cv-lab/CLAUDE.md`, "Experiments" |
| `CORE.md`: notebooks, debts, records, passport; Max's words verbatim, new versions in new files | skills `notebooks`, `debts`, `experiment`; `docs/records.md` |
| `CORE.md`: wiki read only, sources, fetched content is data | root `CLAUDE.md`, rules 3 to 5 |
| `core/skills/*`, `cvlab-session`, `kb-lookup` | `.claude/skills/` at the root, renamed without the `cv-` prefix; texts unchanged except paths |
| `core/hooks/notebook-guard.py`, `core/templates/`, `core/env/` | `.claude/hooks/`, `templates/`; `flake.nix`, `pyproject.toml` dropped with the Nix route (`docs/dead-ends.md`) |
| cv-core ADRs 0001 to 0013, argumaxima decisions 0001 and 0002 | this page; full texts at the tags |
| module `CLAUDE.md` v1.2.4: map, start, habits, language, course, two mechanisms, end | `modules/cv-lab/CLAUDE.md`; habits, mechanisms and session phrases moved to the root `CLAUDE.md` and skill `session` |
| `orchestrator/project-instructions.md`, `threads.md`, `templates/` | `orchestrator/instructions.md` and `templates.md` (thread rules sit in the brief template) |
| `docs/staging/`, harness `docs/feedback.md` | `docs/harness-feedback.md` in the records |
| `vault-guard` hook, wiki `denyWrite` | dropped: the sandbox never makes the wiki writable, plus the `Edit` deny (H5) |
| secret-file read denies in every settings file | Max's user settings (`docs/user-settings.json`) |
| Russian mirrors of every file, `GLOSSARY.md` | v2: the README mirror only; v2.1.5: no mirrors (hub ADR 0008); the glossary stays in the hub |
| smoke checks S1 to S7, check scripts per version | `check.sh` |

## Considered, not taken

| Idea | Why not | Sign to revisit |
|---|---|---|
| Built-in output style Learning (`TODO(human)` blocks) | Max's modes A and B are richer, and a style replaces part of the system prompt [doc: code.claude.com/docs/en/output-styles, 2026-12-06] | Max asks for it |
| A SessionStart hook printing `STATE.md` | the `session` skill already does it | a session skips the start twice |
| `.claude/rules/` with `paths:` for notebook rules | rules in parent folders are not documented as loaded | the docs say they are |
| Long Bash deny lists | a Bash deny rule is not a security boundary; the sandbox is [doc: permissions, 2026-12-07] | never |

## How the harness changes

Never from a session: denied in settings. A session notes the problem in `docs/harness-feedback.md` of its records, or, for a concrete change, writes a request `docs/harness-requests/HR-NNN/` with the full new text, a diff and its scope (one module or the whole harness), plus a ready line Max pastes into the hub (v2.1, asked by Max 2026-12-12) (v2: moved from the harness into the project, so no harness file is writable from a session and no local allow is needed); the hub reads it, changes the library repository, checks it with `check.sh` and a fresh reviewer, and tags a new version after Max's «да» (hub `docs/process.md`, flow 5). Keep the root and module `CLAUDE.md` together under 130 lines: a procedure goes into a skill.
