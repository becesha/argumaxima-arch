---
name: experiment
description: Run a CV/ML experiment through the three-mode pipeline (exploration, experimental mode, fundamental check, then synthesis) with a rigour profile chosen with Max, the Karpathy recipe as the checklist, nested child experiments and the record templates. Use for any choice that needs an answer - a model, an approach, an augmentation set, a hyperparameter, a data treatment - and when Max says "эксперимент", "сравним", "абляция", "проверим".
---

# experiment

Why: `docs/design.md`, "Experiments" and "Records". Templates: `templates/experiment/` of the harness (`../../templates/` from a module folder).

## 1. Before anything runs

Paths: experiment folders live in the module's records in the project repository.

1. Name the one question the experiment answers. Two questions are two experiments.
2. Choose the rigour profile with Max (one question with options, your recommendation first and why). The requirements apply from the fundamental check on; exploration and the experimental mode stay free:

| Profile | For | What the fundamental check requires |
|---|---|---|
| `sketch` | exploration, homework, a quick look | no fundamental check claims leave the folder; results labelled exploratory; no `PREREG.md` |
| `standard` | a choice the project will build on | `PREREG.md` written before the first fundamental run (predictions, "what each result means", fixed config, data, seeds, analysis); a noise threshold from at least 2 seeds; test once; `ENV.md` |
| `paper` | a number that goes public (README, paper, Kaggle write-up) | everything in `standard`, plus: `PREREG.md` committed in git before the first fundamental run; at least 3 seeds and the interval method named; the strongest baseline; no conclusion on a segment under 20 samples; `warn_only: false` in the determinism config; a fresh independent review before the number is published |

   A requirement Max and Claude agree to skip goes into `PLAN.md`, "Profile deviations", with the reason. The thresholds are a starting point, not a law (`docs/design.md`).
3. Ask who writes the code (root `CLAUDE.md`, "How Max works") if it was not asked for this task.
4. Create the folder from `templates/experiment/`: `experiments/EXP-NNN-<slug>/` with `PLAN.md`, `config.yaml`, `REPORT.md`. `PLAN.md` is a living plan; `PREREG.md` comes later.

## 2. The three modes

Every experiment passes them in order. The mode is written in `PLAN.md` (`mode:`) with a dated line in "Mode history".

1. **Разведка (exploration).** Professional notes, free ideas, hypotheses for the fundamental check. Karpathy recipe step 1 lives here: become one with the data (look at many samples, label distributions, duplicates, corrupted files, what a human would need to solve the task). Output: hypotheses in `PLAN.md`; ideas outside scope in `IDEAS.md` of the module's records, created on first use.
2. **Экспериментальный режим (experimental mode).** Try everything the fundamental check may need. Karpathy steps 2 to 5 live here (checklist below). Runs may be messy, but every run is logged in `results/` with its config. Validation only: the test is not touched.
3. **Фундаментальная проверка (fundamental check).** On entry, write `PREREG.md` from `templates/experiment/PREREG.md` (for `paper`, commit it). Then a clean mini-project answers the one question: fresh code path, fixed config, the chosen setup retrained from scratch, test once. Nothing from the experimental mode is reused except the decisions it produced, each with a link.

Then **synthesis**: `REPORT.md` joins the fundamental results into the conclusion, with limits, every departure from `PREREG.md`, and a link to Max's conclusion.

## 3. Recursion

A question that appears inside the experimental mode and needs its own answer becomes a child experiment: `experiments/EXP-NNN-<slug>/children/EXP-NNN.K-<slug>/`, the same templates, its own full cycle and its own profile. A child's fundamental check answers on validation (or a held-out part of the training data); only the fundamental check of a top-level experiment touches the test, and every touch is a line in the dataset card's test access log. Five children looking at one test would tune to it. The parent stays in experimental mode until the child's `REPORT.md` exists, then cites it. A child never edits the parent's files. Depth over 2 is a sign the parent question is too wide: tell Max.

## 4. Karpathy recipe as the checklist

Source: A. Karpathy, "A Recipe for Training Neural Networks", karpathy.github.io/2019/04/25/recipe/ (2019). Tick the items in `PLAN.md`; a skipped item gets a reason.

Exploration:
- [ ] looked at many raw samples and at the label distribution; wrote what surprised

Experimental mode, skeleton first:
- [ ] fixed random seed; no augmentation yet
- [ ] evaluation on the full validation set, with enough significant digits
- [ ] loss at initialization matches the expected value; last layer initialized sensibly
- [ ] human or input-independent baseline measured
- [ ] overfit one batch to near-zero loss
- [ ] training loss goes down when capacity goes up
- [ ] visualized the exact tensor that enters the network
- [ ] visualized predictions on a fixed batch during training
- [ ] checked that samples in a batch do not leak into each other (gradient dependency test)
Then:
- [ ] overfit: a model big enough to overfit, starting from a known architecture
- [ ] regularize: more data first, then augmentation, then the rest, one at a time
- [ ] tune: random search over a few parameters
- [ ] squeeze: ensembles or longer training, only when the question needs it

## 5. Done when

- `PLAN.md` has the profile, mode history, hypotheses, checklist and any profile deviations;
- `PREREG.md` exists for `standard` and `paper`, written before the first fundamental run;
- `results/` holds the raw numbers (CSV or JSON) that `REPORT.md` cites;
- `ENV.md` exists for `standard` and `paper`;
- `REPORT.md` has the answer, limits, a link to Max's conclusion (or "pending Max"), and for `paper` the review addendum;
- a top-level experiment that used the test has its line in the dataset card's test access log;
- the journal entry of the commit names who chose and how it was checked.
