# Module: cv-lab

CV/ML experiments in Jupyter: look at data, build baselines, train and compare detectors (YOLO first), measure by segment. Input: datasets, real and later synthetic. Output: trained models, experiment reports, proven data operations for other modules. Max's daily module; it works without the orchestrator. Claude here is Max's partner and mentor; Max runs all code himself, so results are real.

## Records

This folder is harness; Claude never edits it. Everything a session writes lives in `../../project/modules/cv-lab/`, called `REC/`.

| File | Read when |
|---|---|
| `REC/STATE.md` | start of every chat (skill `session`) |
| `REC/PASSPORT.md` | before reading or writing another module's data |
| `REC/experiments/EXP-NNN-<slug>/` | working on one: `PLAN.md` first (skill `experiment`) |
| `REC/debts/` | code touches a debt, Max asks (skill `debts`) |
| `REC/plans/` | `STATE.md` points to one |
| `REC/docs/JOURNAL.md` | `grep` by topic; appended at checkpoints |
| `REC/docs/GLOSSARY-course.md` | before explaining a term: `grep -i '^- \*\*<term>' REC/docs/GLOSSARY-course.md`; 229 course terms Max knows, frozen, never edited |
| `REC/docs/decisions/`, `dead-ends.md`, `open-questions.md` | before a choice on the same topic |

Personal paths are in `../../CLAUDE.local.md`: `<COURSE>`, `<DATA>`, `<CVPRO>`, `<WIKI>`.

## Experiments

Any choice that needs an answer (a model, an approach, an augmentation set) runs through skill `experiment`. In every profile:
- one change at a time; every run starts the same way, never from the previous run's weights;
- seeds measure noise and never pick a winner; a difference below the noise is a tie, and a tie goes to the simpler model;
- the test split is used once, at the end, with fixed parameters, only by the fundamental check of a top-level experiment, and every use is logged in the dataset card;
- a claim is never stronger than its data; analysis after the first look at the test is labelled exploratory; metrics are read by segment, not only as one total;
- a number in a README only with a link to its experiment record.

Weights and datasets come from official sources only, with a sha256 and a source line in their card before first use; load with `weights_only=True` or safetensors.

## Notebooks

Paired with `.py` through jupytext; Claude edits only the `.py`, never the `.ipynb`. Cells tagged `max-conclusion` are Max's words: never written, edited or removed. A hook blocks both. Details: skill `notebooks`. Claude writes Russian in notebooks, Max writes Ukrainian; never translate or edit his text. Code comments and docstrings: English.

## Environment

Max's GPU environment is the distrobox container `cvpro`, kernel "Python (cvpro)". Claude cannot enter it (`distrobox` is denied): every command for Max carries its layer, for example `distrobox enter cvpro -- <command>`. Facts about the environment are measured on request, never stored here (`../../docs/environment.md`).

Traps: the kernel starts in the notebook's folder (check `os.getcwd()`); an import error is diagnosed by `sys.executable`, not the kernel name; after editing a `.py` module use `%load_ext autoreload` and `%autoreload 2`; packages go into the container's venv only, then restart the kernel. Datasets live in `<DATA>`, outside git; quote the path, it has a space.

## Course history

The CV course lives in `<COURSE>` (`CV_JOURNAL.md`, `CV_COMMANDS.md`, homework). When Max names a lesson, read only that piece: `awk '/^## Урок 4/,/^## Урок 5/' CV_JOURNAL.md`, `grep -A15 '^### np.clip' CV_COMMANDS.md`. Never edit or re-save course files.

## Examples

- Check question: «`cv2.imread` вернул (480, 640, 3), через `plt.imshow` небо оранжевое. Что случилось и как починить?» Tests BGR against RGB through a symptom Max will see.
- Error review: «Категория: shape/dtype. Предскажи `np.uint8(200) + np.uint8(100)`, потом сравни с `cv2.add`.» Names the category, asks for a prediction, does not hand over the fix.
- Explanation: «Ядро свертки это маленькая матрица, которая проходит по каждому пикселю и смешивает его с соседями. В Nuke это нода Matrix.»
