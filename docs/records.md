# Record format and its fit to paper and Kaggle norms

Date: 2026-12-05. Why: `docs/design.md`, "Records". Base: the Drone SR records and the `cv-lab` experiment folder (hub `data/cv-mentor/09-coursework-and-evidence-structure.md`, private). Standards collected by `web-researcher` on 2026-12-05 from the sources in section 3. Updated 2026-12-06 after the fresh substance review: `PREREG.md`, the test access log, the two repositories.

Repository column: H is the harness repository, P the project repository (hub ADR 0007). A session never writes in H; feedback on the harness is `docs/harness-feedback.md` in the records.

## 1. The records

| Record | Answers | Template | Written | Repo |
|---|---|---|---|---|
| `STATE.md` | where the module is now; escalations | architecture template | rewritten whole at session end |  P |
| `PASSPORT.md` | what the module owns | `templates/passport.md` | rarely |  P |
| `docs/JOURNAL.md` | what happened in each commit, who chose, how it was checked | `templates/journal-entry.md` | append only, one entry per commit `[J-NNN]` | P |
| `docs/decisions/NNNN-*.md` | why we decided so | ADR template | never edited; replaced by a new ADR | P; the harness keeps its own in H |
| `experiments/EXP-NNN-*/PLAN.md` | the question, hypotheses, setup, mode history, profile deviations | `templates/experiment/PLAN.md` | before the first run; a living plan | P |
| `.../PREREG.md` | predictions, what each result means, what is fixed before the fundamental check | `templates/experiment/PREREG.md` | on entry to the fundamental check (`standard`, `paper`); `paper`: committed before the first fundamental run; changes only as dated addendum lines | P |
| `.../config.yaml` | every value the result depends on | `templates/experiment/config.yaml` | before each run | P |
| `.../ENV.md` | the environment of the run | `templates/experiment/env_record.py` | at each run | P |
| `.../results/` | raw numbers, CSV or JSON | | by the code | P |
| `.../REPORT.md` | the answer, numbers, limits, Max's conclusion, review addendum | `templates/experiment/REPORT.md` | synthesis | P |
| `data/<set>/CARD.md`, `MANIFEST.sha256` | what the data is, its exact version, and every use of its test split (test access log) | `templates/dataset-card.md`, `templates/MANIFEST.howto` | when a dataset enters | P (data git-ignored) |
| `models/<name>/CARD.md` | what a released model is and how it performs | `templates/model-card.md` | only for a model that leaves an experiment | P |
| `debts/D-NNN-*.md` | Max's understanding debts | `templates/debt.md` | skill `debts` |  P |
| `docs/wiki-buffer.md` | terms and commands not yet in the wiki | `templates/wiki-buffer.md` | when a term appears |  P |
| `README.md` results table | the public numbers | | a number only with a link to its `REPORT.md` and the exact command | P |

## 2. Mapping to the standards

Every item maps to a field, or to "out of scope" with a reason.

### NeurIPS paper checklist (16 questions)

| # | Item | Field |
|---|---|---|
| 1 | Claims match contributions and scope | `REPORT.md` Answer; "no stronger than the data" rule (skill `experiment`) |
| 2 | Limitations | `REPORT.md` Limits |
| 3 | Theory, assumptions, proofs | out of scope: empirical CV work; assumptions go to `REPORT.md` Limits |
| 4 | Result reproducibility | `config.yaml`, `ENV.md` (with the `pip freeze` hash), the lock file `requirements.lock.txt`, `MANIFEST.sha256`, `REPORT.md` Reproduce |
| 5 | Open access to data and code | README section "Code and data availability" (what is released, where, under which license); dataset card "Distribution"; private data stays out with a reason in the card. An archival release with a DOI (for example Zenodo) is out of scope until a paper is submitted |
| 6 | Experimental settings: splits, hyperparameters, how chosen | `PLAN.md` Setup (split rule, tuning set date), `PREREG.md` fixed setup, `config.yaml`; test use in the dataset card's test access log |
| 7 | Statistical significance | `PLAN.md` Seeds and noise threshold; `REPORT.md` Numbers "± spread (seeds n)"; `paper`: the interval method named in `PREREG.md` (the 95% default is contested, hub plan decisions log) |
| 8 | Compute resources | `PLAN.md` Budget; `REPORT.md` Compute |
| 9 | Code of ethics | dataset card "Personal or sensitive content"; model card "Ethical considerations" |
| 10 | Broader impacts | model card "Intended use" and "Ethical considerations" (only for released models) |
| 11 | Safeguards for high-risk release | out of scope for now: no high-misuse models or data are released; revisit if a public model of people or plates appears |
| 12 | Licenses of existing assets | `PLAN.md` Assets; dataset and model card license fields |
| 13 | New assets documented | dataset card, model card |
| 14 | Crowdsourcing and human subjects | dataset card "Collection" (consent where people appear); otherwise n/a |
| 15 | IRB approvals | out of scope: no studies with participants |
| 16 | LLM usage declaration | `PLAN.md` "LLM use"; journal "Code by" and "Chosen by" |

Source: [doc: neurips.cc/public/guides/PaperChecklist, page labelled 2026, checked 2026-12-05].

### Model Cards (Mitchell et al. 2019) and the Hugging Face model card

| Section | Field |
|---|---|
| Model details | model card "Model details" (with base weights source and sha256) |
| Intended use | model card "Intended use" |
| Factors | model card "Factors"; `PLAN.md` segments |
| Metrics | `PLAN.md` metric definitions; model card "Metrics" |
| Evaluation data, training data | dataset card links and manifest hashes |
| Quantitative analyses | `REPORT.md` By segment; model card links to EXP |
| Ethical considerations, caveats | model card last section |
| HF metadata, `model-index` | model card YAML front matter; each result has `source: EXP-NNN` |
| HF environmental impact | `REPORT.md` Compute (hardware, hours); CO2 out of scope until a public model card needs it |

Sources: [paper: arXiv 1810.03993]; [doc: huggingface.co/docs/hub/model-card-annotated, checked 2026-12-05]; [doc: huggingface.co/docs/hub/model-cards, checked 2026-12-05].

### Datasheets for Datasets (Gebru et al.) and the Hugging Face dataset card

| Section | Field |
|---|---|
| Motivation | dataset card "Motivation" |
| Composition (instances, labels, splits, errors, people) | dataset card "Composition" |
| Collection process | dataset card "Collection" |
| Preprocessing, cleaning, labeling | dataset card "Preprocessing" |
| Uses | dataset card "Uses" |
| Distribution | dataset card "Source and integrity" (license, may it be published) and "Distribution and maintenance" |
| Maintenance | dataset card "Distribution and maintenance"; a new version is a new manifest hash |
| HF metadata | dataset card YAML front matter (`license`, `task_categories`, `size_categories`, `pretty_name`) |

Sources: [paper: arXiv 1803.09010]; [doc: huggingface.co/docs/hub/datasets-cards, checked 2026-12-05].

### Papers with Code: ML Code Completeness Checklist

| Item | Field |
|---|---|
| Dependencies | `requirements.lock.txt` (`pip freeze` of the container) |
| Training code | module code; `REPORT.md` Reproduce |
| Evaluation code | module code; `REPORT.md` Reproduce |
| Pretrained models | model card with source and sha256 (weights hosted outside git) |
| README with a results table and exact commands | README rule: a number only with a link to `REPORT.md` and its command |

Status: Papers with Code was shut down in July 2025 and redirects to Hugging Face [community: codesota.com/papers-with-code/shutdown, 2025-07; no first-party announcement found]. The checklist itself is still published [doc: github.com/paperswithcode/releasing-research-code, checked 2026-12-05] and became NeurIPS guidance, so it stays as a norm; leaderboards go through the Hugging Face `model-index`.

### Kaggle

| Item | Field |
|---|---|
| Winners share source code and documentation | README + `REPORT.md` of the final experiment |
| Open license on the winning code (per competition rules, often MIT or public domain) | out of scope until a competition is entered; the rules of that competition decide |
| Reproducibility | the lock file `requirements.lock.txt` (locally built wheels replaced by their public versions or shipped); `ENV.md` records the Kaggle image versions; seeds in `config.yaml` |
| Code competitions run from a Kaggle notebook | the short final notebook (`NN_final`) is the submission notebook |

Source: [doc: kaggle.com/competitions/arc-prize-2024/rules, checked 2026-12-05]: obligations are set per competition in its Rules tab; no general Kaggle template was found.

## 3. Not found

- The text of the original ML Reproducibility Checklist (Pineau): the PDF was unreadable; its items are covered by NeurIPS questions 4 to 8.
- A general Kaggle winner documentation template and written Kaggle notebook norms.
- The Hugging Face dataset card body section guide (`README_guide.md`).
