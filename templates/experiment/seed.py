"""Seed everything an experiment touches (docs/environment.md). Import and call once at the top of a run."""
import os
import random

import numpy as np
import torch


def seed_everything(seed: int, deterministic: bool = True, warn_only: bool = False) -> torch.Generator:
    """Seed Python, NumPy and PyTorch; return a generator for DataLoader(generator=...).

    warn_only=False (required by the paper profile) raises on a nondeterministic op.
    warn_only=True only warns: fused attention backends then stay nondeterministic,
    and ENV.md records it.
    """
    os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)  # seeds CPU and all CUDA devices
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(deterministic, warn_only=warn_only)
    g = torch.Generator()
    g.manual_seed(seed)
    return g


def worker_init_fn(worker_id: int) -> None:
    """Pass as DataLoader(worker_init_fn=...): seeds NumPy and random in each worker."""
    worker_seed = torch.initial_seed() % 2**32
    np.random.seed(worker_seed)
    random.seed(worker_seed)
