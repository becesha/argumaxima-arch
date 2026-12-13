# Orchestrator templates

Two templates: a brief starts a thread and is not kept; a plan file is kept in the module's records. Fill every field; a reader without the orchestrator's chat must be able to act on either.

## Brief

```markdown
Speak Russian with Max. You are a <research | review | build | learn> thread of the ArguMaxima orchestrator, started in `<ArguMaxima/ | ArguMaxima/modules/<id>/>`.

## Why
<How the result will be used, in one or two sentences.>

## Sources
- Read first: `project/STATE.md` (from a module folder `../../project/STATE.md`) and, for a module thread, the module's `STATE.md` and `PASSPORT.md`.
- For this task: <paths, URLs, the plan file `project/modules/<id>/plans/P-NNN-<slug>.md`>.
- Already known: <facts with their source, so the thread does not look them up again>.

## About Max
<Only what this task needs: what he knows, what he is learning, how he wants it explained.>

## Decided at the start
Task type: <...>. Who writes the code: <mode A | B | C | mixed by stage>. Rigour profile, for an experiment: <sketch | standard | paper>. Срочно: <yes | no>.

## Rules of this thread
- Read only what the task needs: grep first, then read what grep found.
- research and review write only their report; research returns raw facts with source and date plus a list of what was not found; review ranks findings with file and line and never reads the builder's notes.
- A root build thread writes only `project/STATE.md`, `project/docs/`, its report and new plan files in `project/modules/<id>/plans/`. A plan is never edited after the module starts it; a change is a new plan that names the one it replaces.
- Writes only: <files or folders>. One writer: <no module session is open in `modules/<id>/` | Max confirmed>.
- Rules Max added for this task: <none | list>.
- Where this brief and the `CLAUDE.md` files disagree, say so in the report instead of guessing.

## Task
<Goal in one sentence.>

Done when:
- <checkable criterion>

## Report
End with: what was done; files written; what was checked and how; what was not found or is unverified; open questions; one line for Max. Write it to <`project/reports/YYYY-MM-DD-<slug>.md` | `project/modules/<id>/reports/YYYY-MM-DD-<slug>.md`>, never edited later. Self-check first: every path you name exists (`ls`); Russian text has no em dashes or letter "yo".
```

## Plan file

`project/modules/<id>/plans/P-NNN-<slug>.md`, NNN the next free number in that folder. Written by a root thread, read by the module.

```markdown
# P-NNN: <title>

- Date: YYYY-MM-DD. Harness version: <`git describe --tags --dirty` of the harness>.
- Module: `<id>`. Answers escalation: <date and title of the entry in the module's STATE.md | none>. Replaces: <P-NNN | none>.

## Goal
<One sentence: the question to answer or the thing to deliver.>

## Context
<What the module needs and does not have: decisions taken with Max, facts from other modules with their file, links.>

## Decided with Max
Task type: <learn | build>. Who writes the code: <...>. Rigour profile: <...>.

## Steps
1. <step, with what it produces>

## Done when
- <checkable criterion>

## Back to the orchestrator
<What the module writes when done, and where: an experiment record, a line in its STATE.md, an escalation marked closed.>
```
