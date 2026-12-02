"""Recorded baseline outputs for every CEC2020 problem.

Each problem has its own CSV under ``tests/fixtures/rwco/data/`` holding the
input vector and the objective / constraint values it produced. The files serve
two purposes:

* **regression** - any later change to a formula shows up as a diff against a
  number someone reviewed;
* **documentation** - the file states which implementation produced it
  (``source,legacy`` for the problems whose pre-refactor values are still
  comparable, ``source,snapshot`` otherwise).

Values are written with ``repr(float)`` so they round-trip exactly, and
constraints are sorted because their order is a porting choice.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import TYPE_CHECKING, Any

import numpy as np

import enoppy.paper_based.rwco_2020 as rwco
from enoppy.paper_based import _rwco_2020_legacy as legacy
from tests.paper_based._rwco_support import REFERENCE, SEEDS, make_problem, random_point

if TYPE_CHECKING:
    from enoppy.engineer import EngineerBase

#: Where the per-problem CSV files live.
DATA_DIR: Path = Path(__file__).parent.parent / "fixtures" / "rwco" / "data"

#: Seeds recorded for every problem. Two is enough to catch formula drift while
#: keeping the largest files (RC36 has 158 variables + 148 constraints) small.
SAMPLES: tuple[int, ...] = tuple(SEEDS[:2])

#: Problems whose baseline still comes from the frozen pre-refactor module:
#: these are exactly the ones whose old implementation exists and agrees with
#: the official suite. Everything else is a snapshot of the current package.
LEGACY_SOURCE: frozenset[str] = frozenset({"RC03", "RC04", "RC05", "RC07", "RC08", "RC09", "RC10", "RC15", "RC16", "RC17", "RC19", "RC21"})

KINDS: tuple[str, ...] = ("x", "objs", "cons")


def path_for(rc: str) -> Path:
    """Return the CSV path for one benchmark code, e.g. ``data/RC01.csv``."""
    return DATA_DIR / f"{rc}.csv"


def _legacy_problem(rc: str) -> EngineerBase:
    """Instantiate the frozen pre-refactor class that shares ``rc``'s name."""
    problem: EngineerBase = getattr(legacy, getattr(rwco, rc).__name__)()
    return problem


def capture(rc: str) -> dict[str, Any]:
    """Compute the baseline record for ``rc`` from its declared source."""
    _name, dims, n_cons, f_global = REFERENCE[rc]
    source = "legacy" if rc in LEGACY_SOURCE else "snapshot"
    samples = []
    for seed in SAMPLES:
        model = _legacy_problem(rc) if source == "legacy" else make_problem(rc)
        x = random_point(model, seed)
        objs = np.asarray(model.objectives(x), dtype=float).ravel()
        cons = np.sort(np.asarray(model.constraints(x), dtype=float).ravel())
        samples.append({"seed": seed, "x": np.asarray(x, dtype=float), "objs": objs, "cons": cons})
    return {
        "rc": rc,
        "class": getattr(rwco, rc).__name__,
        "dims": dims,
        "n_cons": n_cons,
        "f_global": f_global,
        "source": source,
        "samples": samples,
    }


def write(record: dict[str, Any]) -> Path:
    """Serialise one record to its CSV file and return the path."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    destination = path_for(record["rc"])
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(f"# rc,{record['rc']}\n")
        handle.write(f"# class,{record['class']}\n")
        handle.write(f"# dims,{record['dims']}\n")
        handle.write(f"# n_cons,{record['n_cons']}\n")
        handle.write(f"# f_global,{record['f_global']!r}\n")
        handle.write(f"# source,{record['source']}\n")
        writer = csv.writer(handle)
        writer.writerow(["seed", "kind", "index", "value"])
        for sample in record["samples"]:
            for kind in KINDS:
                for index, value in enumerate(sample[kind]):
                    writer.writerow([sample["seed"], kind, index, repr(float(value))])
    return destination


def load(rc: str) -> dict[str, Any]:
    """Read one CSV file back into the same structure :func:`capture` returns."""
    text = path_for(rc).read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    for line in text:
        if line.startswith("#"):
            key, _, value = line[1:].partition(",")
            meta[key.strip()] = value.strip()

    rows = list(csv.DictReader(line for line in text if not line.startswith("#")))
    if not rows:
        msg = f"{path_for(rc)} contains no samples"
        raise ValueError(msg)

    grouped: dict[int, dict[str, list[tuple[int, float]]]] = {}
    for row in rows:
        seed = int(row["seed"])
        kind = row["kind"]
        if kind not in KINDS:
            msg = f"{path_for(rc)}: unknown kind {kind!r}"
            raise ValueError(msg)
        grouped.setdefault(seed, {}).setdefault(kind, []).append((int(row["index"]), float(row["value"])))

    samples = []
    for seed in sorted(grouped):
        buckets = grouped[seed]
        sample: dict[str, Any] = {"seed": seed}
        for kind in KINDS:
            if kind not in buckets:
                msg = f"{path_for(rc)}: seed {seed} is missing the {kind!r} column"
                raise ValueError(msg)
            entries = sorted(buckets[kind])
            if [i for i, _ in entries] != list(range(len(entries))):
                msg = f"{path_for(rc)}: seed {seed}, {kind!r} has a gap or duplicate index"
                raise ValueError(msg)
            sample[kind] = np.asarray([v for _, v in entries], dtype=float)
        samples.append(sample)

    return {
        "rc": rc,
        "class": meta["class"],
        "dims": int(meta["dims"]),
        "n_cons": int(meta["n_cons"]),
        "f_global": float(meta["f_global"]),
        "source": meta["source"],
        "samples": samples,
    }


def records_equal(left: dict[str, Any], right: dict[str, Any]) -> bool:
    """Return whether two records agree exactly (NaN compares equal to NaN)."""
    for key in ("rc", "class", "dims", "n_cons", "source"):
        if left[key] != right[key]:
            return False
    if not np.isclose(left["f_global"], right["f_global"], rtol=0, atol=1e-12):
        return False
    if len(left["samples"]) != len(right["samples"]):
        return False
    for a, b in zip(left["samples"], right["samples"], strict=True):
        if a["seed"] != b["seed"]:
            return False
        for kind in KINDS:
            if not np.array_equal(a[kind], b[kind], equal_nan=True):
                return False
    return True
