<!-- REQUEST.md of a harness request: docs/harness-requests/HR-NNN-<slug>/ in the records of the session that writes it (root CLAUDE.md, rule 8). Files of the change sit next to it. The hub applies it in its flow "new version of an architecture"; a session never applies it. -->
# HR-NNN: <short title>

- **Date:** YYYY-MM-DD · **Harness version:** <git -C <harness root> describe --tags --dirty>
- **Scope:** module `<id>` (`modules/<id>/`) | whole harness (root: `CLAUDE.md`, `.claude/`, `templates/`, `docs/`, `orchestrator/`)
- **Files to change:** paths from the harness root
- **Asked by:** Max | proposed by Claude, Max agreed in chat on YYYY-MM-DD

## What happened

The situation with evidence: quoted messages, command output, the rule that got in the way or was missing.

## Change

Why this change, which risk it closes or which friction it removes. The full new text of each file is in `new/<path>`; `change.diff` is the unified diff against the current harness (`diff -u`).

## Check

How the hub can see it works: a `check.sh` line, a paper-test request, a live probe.

## Line for the hub

Paste into a hub thread, one line, with the scope named:

`обнови обвязку argumaxima, модуль <id>: запрос HR-NNN в project/modules/<id>/docs/harness-requests/HR-NNN-<slug>/`
`обнови обвязку argumaxima целиком: запрос HR-NNN в project/<records>/docs/harness-requests/HR-NNN-<slug>/`
