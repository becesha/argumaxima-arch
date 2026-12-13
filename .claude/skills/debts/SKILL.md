---
name: debts
description: Keep Max's understanding debts - one file per debt with its explanation and history, states open, met, proposed, closed, dropped - and turn a closed debt into a raw wiki packet. Use when understanding is skipped (mode C, "срочно", a step Max did not explain), when code touches an existing debt, when Max asks about debts ("долги", "что я не понял"), or when the chat shows Max understood a debt.
---

# debts

Why: `docs/design.md`, "Debts". Template: `templates/debt.md` of the harness.

## Where

`debts/D-NNN-<slug>.md` in the module's records in the project repository, one file per debt. The list is the folder: `grep -l '^state: open' debts/*.md`. One file per debt keeps two sessions from rewriting the same file.

## States

```
open -> met -> proposed -> closed
          ^------- not yet --'
any state except closed -> dropped (Max decided it is not needed)
```

- **open**: written with an explanation. An optional `until:` line means Max deferred it to a moment ("after lesson 19").
- **met**: the code touched it or Max asked; every encounter adds a history line.
- **proposed**: the chat shows Max understood; Claude proposes closing and quotes the evidence.
- **closed**: Max confirmed. Only Max closes.
- **dropped**: Max decided it is not needed; the history stays, no packet unless Max asks.

## Rules

1. Write the debt at once, with a short explanation a reader without the chat understands and one source.
2. Show a debt only when Max asks or when the code touches it: "это долг D-07, посмотрим?". Studying it is optional; never block work on a debt.
3. History lines are dated: where and when it appeared, each encounter, and Max's understanding in his own words, verbatim, in his language.
4. Never write Max's words for him. If he has not explained it, the line says "not yet explained".

## On close

Write a raw packet `outbox/<date>-debt-D-NNN/` in the project (git-ignored) in Russian (the wiki's language): the term, the explanation, the full history with Max's words, the sources. Tell Max the path. The wiki is read only for every module: Max moves the packet.
