"""The Engineer base state is private and can only be configured at construction."""

from __future__ import annotations

import numpy as np
import pytest

from enoppy.engineer import Engineer
from enoppy.paper_based.pdo_2022 import WeldedBeamProblem

READ_ONLY = ("bounds", "n_dims", "n_objs", "n_cons", "n_eq_cons", "n_ineq_cons", "epsilon", "w", "f_penalty")


class _Beam(Engineer):
    """Minimal concrete problem used to exercise the base class."""

    _bounds = [(0.0, 1.0)] * 5
    _n_objs = 2
    _n_cons = 3

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective; only the base class is under test."""
        return np.zeros(1)


@pytest.mark.parametrize("attr", READ_ONLY)
def test_shape_is_read_only(attr: str) -> None:
    """The public properties reject assignment, so the shape cannot drift."""
    problem = WeldedBeamProblem()
    with pytest.raises(AttributeError):
        setattr(problem, attr, None)


def test_shape_comes_from_the_constructor() -> None:
    """n_dims is derived from bounds, and the counts are the ones passed in."""
    problem = _Beam()
    assert problem.n_dims == 5
    assert problem.n_objs == 2
    assert problem.n_cons == 3


def test_bounds_and_n_dims_must_agree() -> None:
    """A contradictory shape fails at construction instead of much later."""
    with pytest.raises(ValueError, match="bounds has 2 entries but n_dims is 3"):
        _Beam(n_dims=3, bounds=[(0.0, 1.0)] * 2)


def test_penalty_defaults_and_custom_override() -> None:
    """A callable f_penalty is kept; anything else falls back to the default."""

    def custom(objectives: np.ndarray, constraints: np.ndarray) -> np.ndarray:
        return objectives

    assert _Beam(f_penalty=custom).f_penalty is custom
    fallback = _Beam(f_penalty=None)
    assert fallback.f_penalty == fallback.default_penalty
