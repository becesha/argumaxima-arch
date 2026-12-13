# Passport: cv-lab

- **Responsible for:** CV/ML experiments in Jupyter: looking at data, baselines, training and comparing detectors (YOLO first), metrics by segment (target size in pixels, capture session, background); Max's learning while doing it.
- **Not responsible for:** making or processing datasets (the data modules), work across modules (the orchestrator), the harness (the hub).
- **Owns:** `experiments/`, `debts/`, `docs/` (journal, wiki buffer, decisions, dead ends, open questions, course glossary), dataset cards it creates, trained models until they leave an experiment.
- **Inputs:** datasets on disk outside git with their cards; plans from the orchestrator in `plans/`; contracts in `../../docs/contracts/`.
- **Outputs:** experiment reports (`experiments/*/REPORT.md`), result files in `results/`, model cards, proven data operations described in reports.
- **State:** [STATE.md](STATE.md), section "Where we are"; escalations under `## Escalations`.
- **Harness:** version from `git describe --tags` in the harness.
- **Works alone:** yes. Without the orchestrator only cross-module plans and reviews of the whole are lost.
