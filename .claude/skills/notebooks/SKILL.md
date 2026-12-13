---
name: notebooks
description: Write and change Jupyter notebooks safely - jupytext pairs with .py:percent, Claude edits only the .py, Max's conclusion cells stay verbatim, long and short notebooks, fixed labels, folded details. Use before creating or editing any notebook or its paired .py, and when Max says "ноутбук", "домашка", "допиши этап".
---

# notebooks

Why: `docs/design.md`, "Notebooks". Enforced by the hook `.claude/hooks/notebook-guard.py` for file tools; on the Bash side only the deny rule `Edit(//**/*.ipynb)` and the auto-mode classifier (`docs/harness.md`).

## Pairing

- Every notebook is paired: `name.ipynb` + `name.py` in the percent format. A `jupytext.toml` at the project repository root sets `formats = "ipynb,py:percent"`.
- The `.py` holds the inputs; the `.ipynb` holds the outputs. On opening, jupytext takes inputs from the most recently modified file of the pair.
- Claude edits only the `.py`. Before an edit, Max saves the notebook, or Claude asks him to; the tab may stay open. After the edit, Max reloads the notebook from disk (File, Reload Notebook from Disk); the kernel keeps its variables.
- If JupyterLab shows "File Changed" on a save, the answer is always Revert, never Overwrite: Overwrite writes the old cells over Claude's edit of the `.py` (measured 2026-12-06, `docs/environment.md`, "Measured on 2026-12-06").
- Each notebook names its kernel in the jupytext header (`kernelspec`, see `templates/notebook.py`), so JupyterLab does not pick another environment.
- A new notebook: Claude writes the `.py` with the jupytext header; Max opens it in JupyterLab as a notebook, which creates the pair.

## Max's words

- Cells tagged `max-conclusion` hold Max's conclusions, in his language, verbatim. In the `.py` they look like `# %% [markdown] tags=["max-conclusion"]`.
- Claude never adds, edits or removes such a cell. An empty conclusion stays empty, and the report says "pending Max".
- The hook compares these cells before and after every write and blocks any change.
- One home for the conclusion: the `max-conclusion` cell of the short notebook `NN_final`; `REPORT.md` links to it. Max never writes it twice.

## Two notebooks per experiment

- Long `NN_experiments`: the experimental mode, every decision proved.
- Short `NN_final`: the chosen setup retrained from scratch, test once; every "why" links to the long one. Short in text, not in content.
- A new version is a new file (`_v2`); old files stay untouched.

## Layout

- The main thing on top: what we do, the result, the conclusion in one or two lines.
- Details folded, not removed: text in `<details>`, helper code and long outputs through cell metadata (`jupyter.source_hidden`, `jupyter.outputs_hidden`).
- Fixed labels: «Вывод», «Лайфхак», «Сюрприз», «Під капотом». The mix of Russian and Ukrainian is Max's own set from the original notebooks; keep it as is. Max's conclusion heading is «Висновок Макса», in his language. A Лайфхак or Сюрприз block says what happens, how to check it in one line of code, and the source. No finding, no block.
- A step met for the first time is written out, not hidden in a function. A function that hides defaults gets a folded «Під капотом» block.

## Reading

- Read a notebook without images: `awk 'length($0) < 1000' file.ipynb`, or read the `.py`.
- Claude cannot run cells: when a new output is needed, ask Max to run and save.

## Git

Long experiment notebooks are committed through `nbstripout` (outputs stripped, `.gitattributes` per path, `filter.nbstripout.required true` so a missing filter fails instead of committing outputs: `project-seed/.gitattributes`); short final notebooks keep their outputs for readers. Numbers live in `results/`, not only in outputs.
