# argumaxima-arch

**English** · [Українська](README.uk.md) · [русский](README.ru.md)

The AI harness of ArguMaxima: an orchestrator and autonomous modules for my CV/ML work and learning. Built with [ArchMaxima](https://github.com/becesha/ArchMaxima) and part of its library; works on its own.

> I work mostly in the Claude desktop app (the Code tab). Everything here also works in Claude Code in a terminal.

## Map

```mermaid
flowchart TB
  subgraph HUB["ArchMaxima: the architect"]
    C["Conductor<br/>Claude project chat"] -->|brief| T["Local threads<br/>Claude Code"]
    T --> KB["knowledge/, intake/<br/>what the hub knows"]
    T --> TP["templates/<br/>skeleton of a new architecture"]
  end
  T -->|submodule| ARCH
  subgraph ARCH["argumaxima-arch: one architecture, its own repository"]
    O["Orchestrator<br/>rarely: design, reviews"] -->|plan files| M1["cv-lab<br/>CV/ML work with learning"]
    O -->|plan files| M2["cpp-lab<br/>learning C++"]
  end
  ARCH -->|clone, then git merge vN| W["My working copy<br/>+ project/, private"]
  M1 -->|records| W
  M2 -->|records| W
  W -->|feedback, harness requests| C
  style ARCH stroke-width:3px
```

Open the parts: [ArchMaxima](https://github.com/becesha/ArchMaxima), the architect that built this · [orchestrator](orchestrator/) · [cv-lab](modules/cv-lab/) · [cpp-lab](modules/cpp-lab/) · [shared skills](.claude/skills/). `project/` is private.

## What ArguMaxima is

ArguMaxima is one space for my whole stack of AI architectures. My tasks are specific, and I keep learning and growing, so I wanted the architectures and the projects I work on with them to live in one connected network, without sharing one giant context.

This repository is only the harness of that space: rules, settings, skills, hooks and templates. The project itself, with code, experiments and records, is a separate and much larger repository that lives inside the working copy in `project/` and is not published.

## Why an orchestrator with modules

Context is the scarce resource. One session that carries every module's rules, records and the full history of the project gets expensive, slow and unfocused. So the work is split into two tiers.

- **The orchestrator** is the expensive tier, used rarely: design, reviews, planning across modules. It is the main chat of a Claude project, and its rules live in the project instructions, so daily sessions never load them.
- **Modules** are autonomous architectures and the cheap daily tier. A module session loads only the shared root rules and its own module's rules and records, which keeps the model focused on one kind of work.
- **Focused, not cut off.** When a module needs something outside its own scope, the `kb-lookup` skill searches the project map, other modules' documents and my wiki in a separate context and returns a short answer with paths. The module gets what it needs without carrying all of it.
- **Files are the bridge.** A plan file goes into a module; records and escalations come back. Any session can be replaced, and nothing lives only in a chat.
- **Two repositories.** Upgrading the harness never touches the project's results, and every record names the harness version it was made with.

## Modules

| Module | Kind | What |
|---|---|---|
| `cv-lab` | working module with learning built in | CV, ML and DL experiments in Jupyter, with records good enough for a paper or a Kaggle write-up |
| `cpp-lab` | learning module | C++ for an edge board: I learn the tools I need, then write code for the board; the toolchain comes from a Nix flake |

## How it works

```mermaid
flowchart TB
  Max((Max))
  subgraph G1["git 1: harness (this repository)"]
    RC["CLAUDE.md<br/>rules for every session"]
    CL[".claude/<br/>settings, shared skills, notebook hook"]
    MH["modules/&lt;id&gt;/<br/>CLAUDE.md, settings, seed"]
    OR["orchestrator/<br/>project instructions, brief and plan templates"]
    TPL["templates/<br/>record templates"]
  end
  subgraph G2["git 2: project/ (git-ignored by git 1)"]
    PS["STATE.md, docs/<br/>the whole project"]
    MR["modules/&lt;id&gt;/<br/>STATE, PASSPORT, plans, experiments, debts"]
  end
  Max -->|daily| MS["Module session<br/>claude in modules/&lt;id&gt;/"]
  Max -->|rarely: design, review, cross-module| O["Orchestrator<br/>Claude project main chat"]
  OR --> O
  O -->|brief| T["Local thread<br/>root or module folder"]
  RC --> MS
  RC --> T
  CL --> MS
  CL --> T
  MH --> MS
  TPL --> MS
  MS -->|records, escalations| MR
  T -->|plan file, reports| MR
  T --> PS
```

Modules are the cheap daily tier and work alone; the orchestrator is the expensive tier, used rarely. They talk only through files: a plan file goes into a module, records and escalations come back. A module session starts in `modules/<id>/` and still gets the root `CLAUDE.md`, the root `CLAUDE.local.md` and the shared skills, because Claude Code reads them from parent folders; settings and hooks load only from the start folder, so each module carries its own full settings file. Details: `docs/design.md`.

## What is inside

| Path | What |
|---|---|
| `CLAUDE.md` | rules for every session: two repositories, how Max works, the rules |
| `.claude/settings.json` | root sessions: deny and `ask` rules, sandbox, notebook hook |
| `.claude/settings.local.example.json` | template of the git-ignored local settings: wiki read, project docs read, wiki write denied, `project/.git` writable |
| `.claude/skills/` | `session`, `experiment`, `debts`, `notebooks`, `kb-lookup`: one copy for every module |
| `.claude/hooks/notebook-guard.py` | blocks writes to `.ipynb` and to Max's conclusion blocks |
| `modules/` | module harnesses: `cv-lab`, Max's daily CV/ML module; `cpp-lab`, C++ for the edge board (since v2.1) |
| `orchestrator/` | the project instructions and the brief and plan templates |
| `templates/` | experiment, exercise, debt, card, passport and journal templates; `seed.py`, `env_record.py` |
| `project-seed/` | empty project records, copied into `project/` once |
| `docs/design.md` | every decision in short, with what was rejected |
| `docs/harness.md` | threats and the mechanism that closes each |
| `docs/brief.md` | goal, environment, sources, open questions |
| `docs/environment.md`, `docs/records.md` | reproducibility; the record format and its norms |
| `docs/user-settings.json` | secret-file read denies for `~/.claude/settings.json` |
| `docs/acceptance.md`, `check.sh` | criteria and the script that checks them |
| `docs/log.md`, `docs/dead-ends.md` | measurements; what did not work |

Some records name files of my private hub and project (`data/...`, `library/cv-core`, `project/...`): you see the names, not the files.

## How to use it

1. Clone this repository as your `ArguMaxima/` folder and the project inside it (layer: host):
   ```bash
   git clone https://github.com/becesha/argumaxima-arch.git ArguMaxima && cd ArguMaxima
   git remote rename origin upstream
   git switch -c mine v2.1.4
   git config core.hooksPath .githooks
   git clone <project-repo> project        # or: git init project && cp -r project-seed/. project/
   git -C project config core.hooksPath .githooks
   ```
2. Copy `.claude/settings.local.example.json` to `.claude/settings.local.json` and put in your absolute paths. Write your personal paths into `CLAUDE.local.md` at the root as `<COURSE>`, `<DATA>`, `<CVPRO>`, `<WIKI>`.
3. Merge `docs/user-settings.json` into `~/.claude/settings.json` (its `permissions.deny` list), so secret files are unreadable in every project.
4. Open each module folder once (`claude` in `modules/cv-lab/` and `modules/cpp-lab/`, or a Local Code session on it in the desktop app) and accept the trust question: until then `additionalDirectories` is ignored [measurement M1, `docs/log.md`].
5. Run `./check.sh --live` and keep its output in `docs/log.md`.
6. Create a Claude project, paste `orchestrator/instructions.md` into its instructions and connect this folder for local threads.

Daily work: `claude` in `modules/<id>/`. In the desktop app: Code tab, Local (not a worktree, not cloud: both lack `project/`), folder `modules/<id>/`. For `cpp-lab`, a session hook loads the toolchain from the module's Nix flake (since v2.1.1); by hand in a terminal: `nix develop ../../project/modules/cpp-lab`. Never start Claude Code in `project/`: settings and hooks would not load there.

Upgrade from a tag; `project/` is not touched:

```bash
git fetch upstream --tags
git diff v2.1.4 v2.1.5 --stat   # the next tag you upgrade to
git merge v2.1.5
./check.sh --live
```

## Status

v2.1, 2026-12-12: the module `cpp-lab`, C++ for the edge board (`docs/cpp-lab-brief.md`). v2, 2026-12-07: the core (cv-core) is merged into this repository; shared skills and the hook live once at the root; the orchestrator layer is two files; secret denies moved to user settings; the README in Russian only (in this public copy: Ukrainian and Russian). Earlier versions are kept in my private repository; `docs/design.md` records every decision and what it replaced. The public history starts at v2.1.4.
