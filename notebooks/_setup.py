"""Path bootstrap for lab notebooks.

Resolves the repo root (where `app/`, `scripts/`, `data/` live) regardless of
where Jupyter was launched from. Used by all 4 notebooks:

    import _setup  # noqa: F401   -- adds repo root to sys.path

Why: `sys.path.insert(0, "../scripts")` is cwd-relative and silently breaks
when the notebook runs from CI or a different working directory. Prefer
`_REPO_ROOT` over cwd. Note: Jupyter cells have no `__file__`, so we fall back
to cwd / parent when this file is executed as notebook source.
"""
from __future__ import annotations

import sys
from pathlib import Path


def _repo_root() -> Path:
    try:
        anchor = Path(__file__).resolve()
    except NameError:
        anchor = None
    if anchor is not None and anchor.is_file():
        root = anchor.parent.parent
        if (root / "app").is_dir():
            return root
    cwd = Path.cwd().resolve()
    for candidate in (cwd, cwd.parent):
        if (candidate / "app").is_dir() and (candidate / "notebooks").is_dir():
            return candidate
    raise RuntimeError(
        "Cannot find repo root (folder with app/ + notebooks/). "
        "Open Jupyter from the lab repo or run: cd <repo> then jupyter lab."
    )


_REPO_ROOT = _repo_root()
REPO_ROOT = _REPO_ROOT
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))
