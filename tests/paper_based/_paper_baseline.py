"""Recorded baseline outputs for the problems outside the CEC2020 suite.

One CSV per class under ``tests/fixtures/<module>/<Class>.csv``. They are
regression snapshots of the current formulas, not proof that those formulas
match their papers. Refresh with ``--update-baseline``; never hand-edit them.
"""

from __future__ import annotations

import csv
import importlib
import inspect
from pathlib import Path
from typing import Any

import numpy as np

from enoppy.engineer import EngineerBase

MODULES: tuple[str, ...] = ("ihaoavoa_2022", "moeosma_2023", "pdo_2022")
SEEDS: tuple[int, ...] = (0, 1)
KINDS: tuple[str, ...] = ("x", "objs", "cons")
DATA_DIR: Path = Path(__file__).parent.parent / "fixtures"


def problem_class(key: str) -> type[EngineerBase]:
    """Return the class for a ``module.Class`` key."""
    module, name = key.split(".")
    cls: type[EngineerBase] = getattr(importlib.import_module(f"enoppy.paper_based.{module}"), name)
    return cls


def _keys() -> list[str]:
    keys = []
    for module in MODULES:
        mod = importlib.import_module(f"enoppy.paper_based.{module}")
        for _, cls in inspect.getmembers(mod, inspect.isclass):
            if issubclass(cls, EngineerBase) and cls.__module__.startswith(f"{mod.__name__}."):
                keys.append(f"{module}.{cls.__name__}")
    return sorted(set(keys))


ALL_PROBLEMS: list[str] = _keys()


def path_for(key: str) -> Path:
    """Return the CSV path for one problem."""
    module, name = key.split(".")
    return DATA_DIR / module / f"{name}.csv"


def evaluate_at(problem: EngineerBase, x: np.ndarray) -> dict[str, np.ndarray]:
    """Compute objectives and constraints at an already amended solution."""
    return {
        "x": x,
        "objs": np.asarray(problem.objectives(x.copy()), dtype=float).ravel(),
        "cons": np.asarray(problem.constraints(x.copy()), dtype=float).ravel(),
    }


def capture(key: str) -> list[dict[str, Any]]:
    """Compute one sample per seed at a random point with finite values.

    ``x`` is recorded after ``amend_position``, so discrete variables hold the
    values the formulas really use.
    """
    problem = problem_class(key)()
    samples = []
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        x = np.asarray(problem.amend_position(rng.uniform(problem.lb, problem.ub), problem.lb, problem.ub), dtype=float)
        sample = evaluate_at(problem, x)
        if not (np.isfinite(sample["objs"]).all() and np.isfinite(sample["cons"]).all()):
            msg = f"{key}: non-finite values at seed {seed}"
            raise ValueError(msg)
        samples.append({"seed": seed, **sample})
    return samples


def write(key: str) -> None:
    """Capture one problem and write its CSV file."""
    destination = path_for(key)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["seed", "kind", "index", "value"])
        for sample in capture(key):
            for kind in KINDS:
                for index, value in enumerate(sample[kind]):
                    writer.writerow([sample["seed"], kind, index, repr(float(value))])


def load(key: str) -> dict[int, dict[str, np.ndarray]]:
    """Read one CSV file as ``{seed: {kind: values}}``."""
    grouped: dict[int, dict[str, list[float]]] = {}
    with path_for(key).open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            grouped.setdefault(int(row["seed"]), {}).setdefault(row["kind"], []).append(float(row["value"]))
    # An unconstrained problem has no "cons" rows, hence the default.
    return {seed: {kind: np.asarray(kinds.get(kind, [])) for kind in KINDS} for seed, kinds in grouped.items()}
