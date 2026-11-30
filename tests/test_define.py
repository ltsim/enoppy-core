"""Tests for the enoppy.define decorator."""

from __future__ import annotations

from typing import ClassVar

import numpy as np
import pytest

from enoppy.define import define, frozen
from enoppy.engineer import Engineer


@define(name="Declared beam", bounds=[(0.01, 100.0)] * 5, n_cons=1)
class DeclaredBeam(Engineer):
    """Cantilever beam declared through the decorator."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the weight ``0.6224 * sum(x)``."""
        return np.array([0.6224 * np.sum(x)])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return the single stress constraint."""
        return np.array([61 / np.sum(x[0] ** 3) - 2])


def test_decorator_returns_the_same_class() -> None:
    """The class is annotated in place, so isinstance and identity hold."""
    assert DeclaredBeam.__name__ == "DeclaredBeam"
    assert issubclass(DeclaredBeam, Engineer)
    assert isinstance(DeclaredBeam(), Engineer)


def test_shape_comes_from_the_declaration() -> None:
    """name, dimensions and counts are readable without a constructor."""
    problem = DeclaredBeam()
    assert problem.name == "Declared beam"
    assert problem.n_dims == 5
    assert problem.n_objs == 1
    assert problem.n_cons == 1
    assert len(problem.lb) == len(problem.ub) == 5
    assert problem.lb[0] == pytest.approx(0.01)


def test_bounds_are_not_shared_between_instances() -> None:
    """A list passed to the decorator cannot be edited through an instance."""
    first, second = DeclaredBeam(), DeclaredBeam()
    assert isinstance(first.bounds, tuple)
    assert first.bounds == second.bounds


def test_ndarray_bounds_are_copied() -> None:
    """An ndarray declaration is copied, so one instance cannot edit the class."""

    @define(name="Array box", bounds=np.array([(0.0, 1.0), (0.0, 2.0)]))
    class ArrayProblem(Engineer):
        """Two variables with ndarray bounds."""

        def objectives(self, x: np.ndarray) -> np.ndarray:
            """Return a constant objective."""
            return np.zeros(1)

    first, second = ArrayProblem(), ArrayProblem()
    assert isinstance(first.bounds, np.ndarray)
    first.bounds[0, 0] = -999.0
    assert second.lb[0] == 0.0
    assert ArrayProblem().lb[0] == 0.0


def test_penalty_is_still_injectable() -> None:
    """The inherited constructor keeps working, which the README documents."""

    def custom(objectives: np.ndarray, constraints: np.ndarray) -> np.ndarray:
        return objectives * 0 + 7.0

    problem = DeclaredBeam(f_penalty=custom)
    assert problem.evaluate(np.ones(5)) == pytest.approx(7.0)


def test_mismatched_dimension_is_rejected() -> None:
    """n_dims that disagrees with bounds fails at decoration, not at use."""
    with pytest.raises(ValueError, match="bounds has 2 entries but n_dims is 3"):

        @define(name="Bad", bounds=[(0.0, 1.0)] * 2, n_dims=3)
        class Bad(Engineer):
            """Contradictory declaration."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


def test_f_global_is_declared() -> None:
    """The best-known value is readable from the class."""

    @define(name="Optimum", bounds=[(0.0, 1.0)], f_global=1.25)
    class Optimal(Engineer):
        """One variable with a published optimum."""

        def objectives(self, x: np.ndarray) -> np.ndarray:
            """Return a constant objective."""
            return np.zeros(1)

    assert Optimal().f_global == 1.25


@define(name="Ration base", bounds=lambda cls: [(0.0, 10.0)] * cls.DIMS, n_dims=lambda cls: cls.DIMS, n_cons=lambda cls: 2 if cls.BEEF else 1)
class _RationBase(Engineer):
    """Shape computed from the subclass's own constants."""

    DIMS: ClassVar[int] = 3
    BEEF: ClassVar[bool] = True

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return the declared number of constraints."""
        return np.zeros(self.n_cons)


class _DairyRation(_RationBase):
    """Same base, fewer ingredients and one constraint."""

    _name = "Dairy ration"
    DIMS = 2
    BEEF = False


def test_lazy_values_are_resolved_per_subclass() -> None:
    """A callable shape sees the subclass's constants, not the base's."""
    assert _RationBase().n_dims == 3
    assert _RationBase().n_cons == 2
    assert _DairyRation().n_dims == 2
    assert _DairyRation().n_cons == 1
    assert _DairyRation().lb.tolist() == [0.0, 0.0]


def test_lazy_bounds_are_not_shared() -> None:
    """A computed box is materialised per instance."""
    first, second = _RationBase(), _RationBase()
    assert first.bounds == ((0.0, 10.0), (0.0, 10.0), (0.0, 10.0))
    assert first.bounds == second.bounds


@define(name="Shape-free", f_global=3.5)
class _ShapeFree(_RationBase):
    """Declares only a name and an optimum; the shape comes from the parent."""


def test_omitted_arguments_are_inherited() -> None:
    """Leaving a value out writes nothing, so the parent's declaration stands."""
    problem = _ShapeFree()
    assert problem.name == "Shape-free"
    assert problem.f_global == 3.5
    assert problem.n_dims == _RationBase().n_dims


def test_required_base_is_enforced_at_decoration() -> None:
    """``of=`` fails when the class does not derive from the given base."""
    with pytest.raises(TypeError, match="must derive from"):

        @define(name="Wrong base", bounds=[(0.0, 1.0)], of=_RationBase)
        class _Unrelated(Engineer):
            """Not a ration problem."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


@define(name="Tuned", bounds=[(0.0, 1.0)], epsilon=1e-6, w=10.0, x_global=np.array([0.25]))
class _Tuned(Engineer):
    """Problem with its own tolerance, weight and known optimum."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


def test_tolerance_weight_and_optimum_are_declared() -> None:
    """epsilon, w and x_global are settable without a constructor."""
    problem = _Tuned()
    assert problem.epsilon == 1e-6
    assert problem.w == 10.0
    assert problem.x_global is not None
    assert problem.x_global.tolist() == [0.25]


def test_instances_do_not_share_x_global() -> None:
    """A declared optimum is copied, so one instance cannot edit the class."""
    first, second = _Tuned(), _Tuned()
    first.x_global[0] = 9.0  # type: ignore[index]
    assert second.x_global is not None
    assert second.x_global[0] == 0.25


def test_frozen_copies_and_locks_its_input() -> None:
    """frozen() detaches the array from its source and refuses later writes."""
    source = np.array([1.0, 2.0])
    frozen_array = frozen(source)
    source[0] = 5.0
    assert frozen_array.tolist() == [1.0, 2.0]
    with pytest.raises(ValueError, match="read-only"):
        frozen_array[0] = 3.0


def test_declared_optimum_is_frozen_on_the_class() -> None:
    """The class-level optimum is read-only, the instance copy is not."""
    declared = _Tuned._x_global  # noqa: SLF001
    assert declared is not None
    assert not declared.flags.writeable
    per_instance = _Tuned().x_global
    assert per_instance is not None
    assert per_instance.flags.writeable
