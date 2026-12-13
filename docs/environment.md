# Environment and reproducibility

The daily environment is Max's existing distrobox GPU container: ubuntu:24.04, CUDA 12.6 and cuDNN, a Python 3.12 venv, OpenCV built with CUDA. Its name and folder are in `CLAUDE.local.md`. The Nix route was tried first and dropped (`docs/dead-ends.md`); its full comparison and commands are in cv-core `v0.2.4`, `docs/environment.md` (hub `library/cv-core`).

## Always, whatever runs it

| What | How | File |
|---|---|---|
| Lock file | the container's `requirements.lock.txt` (`pip freeze`), refreshed after every install, then the container's check script | the container's folder |
| Seeds | `seed_everything(seed)` seeds Python, NumPy and PyTorch, turns off `cudnn.benchmark`, turns on deterministic algorithms; DataLoader gets a seeded generator and `worker_init_fn`; `warn_only` true while exploring, false for `paper` | `templates/experiment/seed.py` |
| Data hashes | `MANIFEST.sha256` per dataset; the dataset version is the hash of the manifest | `templates/MANIFEST.howto` |
| Config per experiment | `config.yaml`; code reads only it | `templates/experiment/config.yaml` |
| Environment record per experiment | `env_record.py` prints `ENV.md`: commit, harness version, `pip freeze` sha256, Python, torch, CUDA, cuDNN, GPU, driver, determinism flags | `templates/experiment/env_record.py` |
| Kernel | each notebook names its kernel in the jupytext header, so JupyterLab never picks another venv | `templates/notebook.py` |
| Honest limits | PyTorch does not promise identical results across releases, commits or platforms | [doc: docs.pytorch.org/docs/2.15/notes/randomness.html, 2026-12-05] |

## Measured on 2026-12-06

| What | Result |
|---|---|
| GPU stack in the container | RTX 4060 Ti; torch 2.14.1+cu126 with a convolution on the GPU; OpenCV 4.14 with CUDA 12.6 and cuDNN 9.10 (`cv2.cuda`, `cv2.dnn`); TensorFlow 2.21, ONNX Runtime CUDA provider, dlib with CUDA; the same in three import orders. Two cuDNN copies can load in one process |
| Lock file | 184 lines after jupytext 1.19.7 and nbstripout 0.9.2; the check passed again after the install. Image by tag, digest not yet recorded |
| jupytext round trip | a `.py` opened as a notebook saves the pair; an edit to the `.py` shows on reopening with outputs kept; with the tab open, saving shows "File Changed": always Revert, never Overwrite |

## Postponed

| Idea | When to add |
|---|---|
| A Containerfile replaying the container on an image pinned by digest | the first public repository with numbers, or a Kaggle write-up |
| The image digest in `ENV.md` | together with the Containerfile |
