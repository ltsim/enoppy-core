"""Recorded-baseline checks for every CEC2020 (RWCO 2020) problem.

Each problem has a CSV under ``tests/fixtures/rwco/data/`` containing the input
vector and the objective / constraint values produced for it. Three checks keep
those files useful:

* the values still match the current models (the regression signal);
* the metadata still matches the published benchmark;
* the file still equals a fresh capture, so it cannot silently drift and
  ``--update-baseline`` has a single, well-defined write path.
"""

from __future__ import annotations

import numpy as np
import pytest

import enoppy.paper_based.rwco_2020 as rwco
from tests.paper_based._baseline import SAMPLES, capture, load, records_equal
from tests.paper_based._rwco_support import ALL_RC, REFERENCE, make_problem

RTOL = 1e-9
ATOL = 1e-12


@pytest.mark.parametrize("rc", ALL_RC)
def test_values_match_baseline(rc: str) -> None:
    """Evaluating at the recorded input reproduces the recorded objective and constraints."""
    problem = make_problem(rc)
    record = load(rc)

    assert len(record["samples"]) == len(SAMPLES), f"{rc}: expected {len(SAMPLES)} recorded samples"
    for sample in record["samples"]:
        x = np.asarray(sample["x"], dtype=float)
        assert len(x) == problem.n_dims, f"{rc}: recorded input has {len(x)} values, problem wants {problem.n_dims}"

        objs = np.asarray(problem.objectives(x), dtype=float).ravel()
        cons = np.sort(np.asarray(problem.constraints(x), dtype=float).ravel())
        np.testing.assert_allclose(objs, sample["objs"], rtol=RTOL, atol=ATOL, equal_nan=True)
        np.testing.assert_allclose(cons, sample["cons"], rtol=RTOL, atol=ATOL, equal_nan=True)


@pytest.mark.parametrize("rc", ALL_RC)
def test_baseline_metadata(rc: str) -> None:
    """The file's header describes the same problem as the published benchmark."""
    record = load(rc)
    _, dims, n_cons, f_best = REFERENCE[rc]

    assert record["class"] == getattr(rwco, rc).__name__
    assert record["dims"] == dims
    assert record["n_cons"] == n_cons
    assert record["f_global"] == pytest.approx(f_best, rel=0, abs=1e-6)
    assert record["source"] in {"legacy", "snapshot"}
    assert len(record["samples"][0]["cons"]) == n_cons


@pytest.mark.parametrize("rc", ALL_RC)
def test_baseline_matches_capture(rc: str) -> None:
    """The file is exactly what the declared source produces right now.

    Run with ``--update-baseline`` to rewrite the files first; the assertion
    then also proves the writer and reader round-trip cleanly.
    """
    stored = load(rc)
    fresh = capture(rc)
    assert records_equal(stored, fresh), f"{rc}: {stored['source']} record no longer matches its source; review the change and re-run with --update-baseline"
