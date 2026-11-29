"""Recorded-baseline checks for the problems outside the CEC2020 suite."""

from __future__ import annotations

import numpy as np
import pytest

from tests.paper_based._paper_baseline import ALL_PROBLEMS, SEEDS, evaluate_at, load, problem_class


def test_every_problem_is_covered() -> None:
    """All 25 classes are discovered."""
    assert len(ALL_PROBLEMS) == 25


@pytest.mark.parametrize("key", ALL_PROBLEMS)
def test_values_match_baseline(key: str) -> None:
    """Evaluating at the recorded input reproduces the recorded objectives and constraints."""
    problem = problem_class(key)()
    record = load(key)

    assert sorted(record) == list(SEEDS)
    for sample in record.values():
        assert len(sample["x"]) == problem.n_dims
        assert len(sample["objs"]) == problem.n_objs
        assert len(sample["cons"]) == problem.n_cons
        actual = evaluate_at(problem, sample["x"])
        np.testing.assert_allclose(actual["objs"], sample["objs"], rtol=1e-9, atol=1e-12)
        np.testing.assert_allclose(actual["cons"], sample["cons"], rtol=1e-9, atol=1e-12)
