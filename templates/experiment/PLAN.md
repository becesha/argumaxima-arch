---
id: EXP-NNN            # child: EXP-NNN.K
title: <one question, as a short phrase>
parent: none           # or EXP-NNN
profile: sketch        # sketch | standard | paper (skill experiment)
mode: exploration      # exploration | experimental | fundamental | synthesis
code_by: Max           # Max | Claude | mixed, asked at task start
deadline: no           # no | "срочно" <date>
---

# EXP-NNN: <title>

<!-- A living plan: mode history, hypotheses, setup and the checklist change as work goes. What is frozen lives in PREREG.md.
     Fields marked (standard) or (paper) are required from that profile up. Delete nothing: write "n/a, because ..." -->

## Question

One question this experiment answers.

## Mode history

- YYYY-MM-DD exploration: <why it started>

## Hypotheses

A living list from exploration and the experimental mode. The formal predictions and the "what each result means" table go into `PREREG.md` on entry to the fundamental check.

| # | Hypothesis | Expected | Source of the idea | Status |
|---|---|---|---|---|

## Setup

- Data: dataset card `<path>`, version (manifest sha256) `<hash>`.
- Splits: rule (by recording session, never by frame); the test is touched only by the fundamental check of a top-level experiment; children work on validation.
- Baselines: the simplest (input-independent or human) and the strongest known one (paper).
- Metrics: names and exact definitions; segments read separately; no conclusion on a segment under 20 samples (paper).
- Seeds: list; noise threshold = largest gap between seeds in a column (standard: at least 2 seeds, paper: at least 3 and a 95% interval).
- Config: `config.yaml`. One change at a time against the parent setup.
- Budget: expected runs, GPU hours, the stop rule.
- Assets: licenses of datasets, weights and code used; source and sha256 of every downloaded file.
- LLM use: what Claude wrote or chose in this experiment (code, analysis, text).

## Karpathy checklist

Copy the checklist from skill `experiment`, section 4, and tick it. A skipped item gets a reason.

## Profile deviations

- <requirement of the profile not met, why, agreed with Max on YYYY-MM-DD>
