---
# Hugging Face compatible metadata (docs: huggingface.co/docs/hub/datasets-cards)
pretty_name: <name>
license: <spdx id or "other">
task_categories: []
size_categories: []
---

# Dataset card: <name>

Template after Datasheets for Datasets (Gebru et al., arXiv 1803.09010). Write "n/a, because ..." instead of deleting a section.

## Source and integrity

- Origin: URL or capture, owner, date obtained.
- Manifest: `MANIFEST.sha256` (one `sha256  path` line per file); its own sha256: `<hash>`.
- License and terms; may it be published (yes / no / derived only).

## Motivation

Why it exists, for which task, who made it.

## Composition

- What one instance is; counts per split and per class.
- Labels: how made, by whom, known errors and noise; duplicates.
- Recommended splits and the rule (by recording session, never by frame).
- Personal or sensitive content (faces, plates, locations) and how it is handled.

## Collection

How, when, with what devices and settings; sampling; consent where people appear.

## Preprocessing

What was done to the raw data; is the raw data kept; code that did it.

## Uses

Intended uses; uses to avoid; known biases (day/night, IR, altitude, weather).

## Test access log

Every use of the test split, one line each. Only the fundamental check of a top-level experiment touches it; a second line for the same question is a finding for the report.

| Date | Experiment | What was evaluated | By |
|---|---|---|---|

## Distribution and maintenance

Where it lives (never inside a public repo unless the license allows), who maintains it, how versions change (new manifest, new hash).
