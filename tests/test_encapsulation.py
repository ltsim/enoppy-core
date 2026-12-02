"""The Engineer base state is private and can only be configured at construction."""

from __future__ import annotations

import numpy as np
import pytest

from enoppy.engineer import EngineerBase
from enoppy.paper_based.pdo_2022 import WeldedBeamProblem

READ_ONLY = ("name", "bounds", "n_dims", "n_objs", "n_cons", "n_eq_cons", "n_ineq_cons", "epsilon", "w", "f_penalty", "f_global", "x_global")


class _Beam(EngineerBase):
    """Minimal concrete problem used to exercise the base class."""

    _bounds = [(0.0, 1.0)] * 5
    _n_objs = 2
    _n_cons = 3

    def objectives(self, x: np.ndarray) -> np.ndarray:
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


class _TwoObjective(EngineerBase):
    """Declares two objectives so an explicit ``n_objs=1`` can be observed."""

    _n_dims = 2
    _n_objs = 2
    _bounds = ((0.0, 1.0), (0.0, 1.0))

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant two-objective vector."""
        return np.zeros(2)


class _ArrayBounds(EngineerBase):
    """Declares its bounds as an ndarray, the mutable case."""

    _n_dims = 2
    _bounds = np.array([(0.0, 1.0), (0.0, 1.0)])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


class _WithOptimum(EngineerBase):
    """Declares both optima as class attributes."""

    _n_dims = 2
    _bounds = ((0.0, 1.0), (0.0, 1.0))
    _f_global = 1.5
    _x_global = np.array([0.5, 0.5])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


def test_explicit_count_beats_the_class_attribute() -> None:
    """A count passed explicitly is used even when it equals the base default."""
    problem = _TwoObjective(n_objs=1)
    assert problem.n_objs == 1


def test_class_optima_are_kept() -> None:
    """f_global and x_global survive construction when declared on the class."""
    problem = _WithOptimum()
    assert problem.f_global == 1.5
    assert problem.x_global is not None


def test_instances_do_not_share_bounds() -> None:
    """Editing one instance's ndarray bounds leaves the class and its siblings alone."""
    first, second = _ArrayBounds(), _ArrayBounds()
    assert isinstance(first.bounds, np.ndarray)
    first.bounds[0, 0] = -999.0
    assert second.lb[0] == 0.0
    assert _ArrayBounds().lb[0] == 0.0
