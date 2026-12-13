#!/usr/bin/env python3
"""Print the environment record of an experiment as Markdown (docs/environment.md).

Usage, from the project repository root, inside the experiment's environment
(the harness is the folder above it):
    python -I ../templates/experiment/env_record.py experiments/EXP-NNN-slug > experiments/EXP-NNN-slug/ENV.md

Measures, never guesses: a value that cannot be read is printed as "unknown".
Reads only; changes nothing.
"""
import datetime
import hashlib
import os
import platform
import subprocess
import sys


def run(*cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "unknown"
    except Exception:
        return "unknown"


def sha(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()[:16]
    except OSError:
        return "absent"


def harness():
    """Version of the harness: `git describe --tags --dirty` of the harness root, two folders above this script."""
    d = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return f"harness {run('git', '-C', d, 'describe', '--tags', '--always', '--dirty')}"


def freeze():
    """sha256 of `pip freeze` of the running interpreter: the installed set, wherever its lock file lives."""
    out = run(sys.executable, "-m", "pip", "freeze")
    return "unknown" if out == "unknown" else hashlib.sha256(out.encode()).hexdigest()[:16]


def dirty():
    try:
        r = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, timeout=20)
        return "unknown" if r.returncode else ("yes" if r.stdout.strip() else "no")
    except Exception:
        return "unknown"


exp = sys.argv[1] if len(sys.argv) > 1 else "."
rows = [
    ("date (UTC)", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")),
    ("git commit", run("git", "rev-parse", "--short", "HEAD")),
    ("uncommitted changes", dirty()),
    ("harness", harness()),
    ("pip freeze sha256", freeze()),
    ("uv.lock sha256", sha("uv.lock")),
    ("container image", os.environ.get("CONTAINER_IMAGE_DIGEST", "none")),
    ("config.yaml sha256", sha(os.path.join(exp, "config.yaml"))),
    ("python", platform.python_version()),
    ("os", platform.platform()),
    ("CUBLAS_WORKSPACE_CONFIG", os.environ.get("CUBLAS_WORKSPACE_CONFIG", "unset")),
]
try:
    import torch
    rows += [
        ("torch", torch.__version__),
        ("torch cuda", str(torch.version.cuda)),
        ("cudnn", str(torch.backends.cudnn.version())),
        ("cuda available", str(torch.cuda.is_available())),
        ("gpu", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "none"),
        ("deterministic algorithms", str(torch.are_deterministic_algorithms_enabled())),
        ("deterministic warn only", str(torch.is_deterministic_algorithms_warn_only_enabled())),
    ]
except Exception:
    rows.append(("torch", "not importable"))
rows.append(("nvidia driver", run("nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader")))

print(f"# Environment record: {os.path.basename(os.path.abspath(exp))}\n")
print("| Field | Value |\n|---|---|")
for k, v in rows:
    print(f"| {k} | {v} |")
