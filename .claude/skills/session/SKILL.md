---
name: session
description: Start, checkpoint and end of a working session in an ArguMaxima module - read the module state and say where we are; on a checkpoint or at the end write the journal entry, wiki buffer, decisions, dead ends, debts and the experiment's living plan, rewrite STATE.md, and propose the commit into the project repository. Use at the start of a working chat, on «чекпоинт», «новый чат», and on «на сегодня все», «давай закончим», «запиши».
---

# session

Names used below. `H` is the harness root: `../..` from a module folder `modules/<id>/`. `REC` is the module's records folder, `H/project/modules/<id>/` (git 2), where `<id>` is the name of the module folder the session started in. Templates are in `H/templates/`. Russian text has no em dashes and no letter "yo".

## Start

1. If `REC/STATE.md` is missing, copy the module's seed into it (`cp -rn project-seed/. H/project/modules/<id>/`) and tell Max.
2. Read `REC/STATE.md`. If it names an open experiment, read only the head of its `PLAN.md` (front matter, "Mode history", the last hypotheses). If it names a plan in `REC/plans/`, read that plan.
3. Harness version: `git -C H describe --tags --dirty`. If it differs from the one in `REC/STATE.md`, say so in one line.
4. Give Max 3 to 5 lines: where we stopped, open items (top 3), open debts touched by today's work, the first action. With open items, offer the warm-up. Then ask the start question of a task (root `CLAUDE.md`, "How Max works") as one question with options, and go no further until Max answers.

## Checkpoint and end

At the end of a session, write without asking whether to record. Write from the conversation and the files, not from memory of the start of a long chat; when unsure, re-read the notebook's `.py` or its saved outputs.

1. **Journal.** Append one entry to `REC/docs/JOURNAL.md` from `H/templates/journal-entry.md`: next free `J-NNN`, what was done, proof (cell, output, run), who chose, who wrote the code, how it was checked, what was learned, Claude's mistakes.
2. **Wiki buffer.** New terms and commands go to `REC/docs/wiki-buffer.md`. Check first: `grep -i '<term>' REC/docs/wiki-buffer.md REC/docs/GLOSSARY-course.md`; a term the module already has is not repeated.
3. **Records.** A real decision: `REC/docs/decisions/NNNN-<slug>.md` from `H/project/docs/decisions/_adr-template.md`. A failure: one line in `REC/docs/dead-ends.md` with the symptom. Unresolved: one line in `REC/docs/open-questions.md`. Debts: skill `debts`. A line in `H/project/docs/INDEX.md` only if Max asks; the index belongs to the project root.
4. **Experiment.** Update the living `PLAN.md` of the open experiment: mode history, hypotheses, checklist, and a "Next" line (what Max runs next).
5. **State.** Rewrite `REC/STATE.md` whole from its seed layout: harness version, where we are, next action, open items (top 3 first), weak topics, escalations, rejected proposals.
6. **Commit.** Show `git -C H/project status --short` and propose one commit: `git -C H/project add modules/<id> && git -C H/project commit -m "<type>(<id>): <what> [J-NNN]"`. The `ask` rule shows it to Max; never commit without his «да».
7. Tell Max in 3 to 5 lines what was written and where (`[written: <files>]`). For a checkpoint, give the first message of the new chat: «Продолжаем. Прочитай STATE.md, скажи где мы и первое действие.»

No file access (Max on the phone): give the journal entry and the new `STATE.md` as ready blocks in the chat, marked «отложенная запись»; write them at the start of the next session with files.
