"""Tests for the enoppy.define decorator.

A problem declares its shape with ``@define`` on a class whose only base is
:class:`~enoppy.engineer.EngineerProblem`; the decorator appends
:class:`~enoppy.engineer.EngineerBase` and returns the concrete class. A class
that already derives from ``EngineerBase`` is returned unchanged, which is the
pre-refactor form kept here for back-compatibility.
"""

from __future__ import annotations

import abc
import pickle
import re
from typing import Any, ClassVar

import numpy as np
import pytest

from enoppy.define import define, frozen
from enoppy.engineer import EngineerBase, EngineerProblem


def _label(class_name: str) -> str:
    """Return a regex matching ``@define``'s ``<module>.<qualname>:`` prefix for ``class_name``."""
    return rf"{re.escape(__name__)}\..*{class_name}: "


@define(name="Declared beam", bounds=[(0.01, 100.0)] * 5, n_cons=1)
class DeclaredBeam(EngineerProblem):
    """Cantilever beam declared through the decorator."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the weight ``0.6224 * sum(x)``."""
        return np.array([0.6224 * np.sum(x)])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return the single stress constraint."""
        return np.array([61 / np.sum(x[0] ** 3) - 2])


class _ExplicitEngineer(EngineerBase):
    """Authored on ``Engineer`` directly, the pre-refactor form."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


ExplicitEngineer = define(name="Back-compatible", bounds=[(0.0, 1.0)])(_ExplicitEngineer)


class _InjectedAuthored(EngineerProblem):
    """Body before ``@define`` injects ``Engineer``."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the sum of the variables."""
        return np.array([np.sum(x)])


InjectedProblem = define(name="Injected", bounds=[(0.0, 1.0)] * 2, n_cons=0)(_InjectedAuthored)

_STRICT_FAILURES: list[tuple[dict[str, Any], type[Exception], str]] = [
    ({"name": 123}, TypeError, "name must be a string"),
    ({"name": ""}, ValueError, "name must not be empty"),
    ({"bounds": None, "n_dims": 0}, ValueError, "n_dims must be >= 1"),
    ({"bounds": None, "n_objs": 0}, ValueError, "n_objs must be >= 1"),
    ({"bounds": None, "n_cons": -1}, ValueError, "n_cons must be >= 0"),
    ({"bounds": None, "n_cons": 2, "n_eq_cons": 1, "n_ineq_cons": 0}, ValueError, "n_cons (2) must equal n_eq_cons + n_ineq_cons (1 + 0)"),
    ({"bounds": np.array([0.0, 1.0])}, ValueError, "bounds must be a 2-D (n, 2) array"),
    ({"bounds": np.empty((0, 2))}, ValueError, "bounds must contain at least one pair"),
    ({"bounds": [(0.0, np.inf)]}, ValueError, "bounds must be finite"),
    ({"bounds": [(1.0, 0.0)]}, ValueError, "every lower bound must be <= its upper bound"),
    ({"f_global": float("inf")}, ValueError, "f_global must be finite"),
    ({"n_dims": 2, "x_global": np.array([0.0, 0.0, 0.0])}, ValueError, "x_global has 3 entries but n_dims is 2"),
    ({"bounds": [(0.0, 1.0)], "x_global": np.array([0.0, 1.0])}, ValueError, "x_global has 2 entries but bounds has 1"),
    ({"bounds": [(0.0, 1.0)] * 2, "x_global": np.array([np.nan, 0.0])}, ValueError, "x_global must be finite"),
    ({"x_global": np.array([5.0, 0.0])}, ValueError, "x_global must lie inside the declared bounds"),
]


def test_decorated_problem_is_an_engineer() -> None:
    """The class is annotated and injected, so isinstance and issubclass hold."""
    assert DeclaredBeam.__name__ == "DeclaredBeam"
    assert isinstance(DeclaredBeam, type)
    assert issubclass(DeclaredBeam, EngineerBase)
    assert isinstance(DeclaredBeam(), EngineerBase)


def test_class_that_already_derives_from_engineer_is_returned_unchanged() -> None:
    """Back-compatibility: an explicit ``Engineer`` base is not re-wrapped."""
    assert ExplicitEngineer is _ExplicitEngineer
    assert _ExplicitEngineer.__bases__ == (EngineerBase,)
    assert _ExplicitEngineer().name == "Back-compatible"


def test_engineer_problem_base_is_already_an_engineer() -> None:
    """A declaration on EngineerProblem is concrete and needs no runtime rewrapping."""
    assert issubclass(_InjectedAuthored, EngineerProblem)
    assert issubclass(_InjectedAuthored, EngineerBase)
    assert InjectedProblem is _InjectedAuthored
    assert InjectedProblem().evaluate(np.array([1.0, 2.0])) == pytest.approx(3.0)


def test_returned_class_keeps_metadata() -> None:
    """The class keeps its name, module, qualname and docstring."""
    assert InjectedProblem.__name__ == _InjectedAuthored.__name__ == "_InjectedAuthored"
    assert InjectedProblem.__module__ == _InjectedAuthored.__module__ == __name__
    assert InjectedProblem.__qualname__ == _InjectedAuthored.__qualname__
    assert InjectedProblem.__doc__ == _InjectedAuthored.__doc__ == "Body before ``@define`` injects ``Engineer``."


@define(name="Pickled", bounds=[(0.0, 1.0)] * 3, n_cons=0)
class PickledProblem(EngineerProblem):
    """Declared the normal way, so the module name matches the generated qualname."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the sum of the variables."""
        return np.array([np.sum(x)])


def test_injected_problem_pickles() -> None:
    """The generated class is reachable by module and qualname, so instances pickle."""
    restored = pickle.loads(pickle.dumps(PickledProblem()))  # noqa: S301
    assert type(restored) is PickledProblem
    assert isinstance(restored, EngineerBase)
    assert restored.name == "Pickled"
    assert restored.n_dims == 3
    assert restored.evaluate(np.array([1.0, 2.0, 3.0])) == pytest.approx(6.0)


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
    class ArrayProblem(EngineerProblem):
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


def test_f_global_is_declared() -> None:
    """The best-known value is readable from the class."""

    @define(name="Optimum", bounds=[(0.0, 1.0)], f_global=1.25)
    class Optimal(EngineerProblem):
        """One variable with a published optimum."""

        def objectives(self, x: np.ndarray) -> np.ndarray:
            """Return a constant objective."""
            return np.zeros(1)

    assert Optimal().f_global == 1.25


@define(name="Ration base", bounds=lambda cls: [(0.0, 10.0)] * cls.DIMS, n_dims=lambda cls: cls.DIMS, n_cons=lambda cls: 2 if cls.BEEF else 1)
class _RationBase(EngineerProblem):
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


@define(name="Resolved callable", bounds=lambda cls: [(0.0, 1.0)] * cls.DIMS, n_dims=lambda cls: cls.DIMS)
class _ResolvedCallable(EngineerProblem):
    """A callable shape that resolves while the class is decorated."""

    DIMS: ClassVar[int] = 4

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


def test_callable_shape_reading_a_class_constant_resolves_at_decoration() -> None:
    """A callable is called once with the decorated class and its result validated."""
    problem = _ResolvedCallable()
    assert problem.n_dims == 4
    assert len(problem.bounds) == 4


@define(name="Deferred base", bounds=lambda cls: [(0.0, 1.0)] * cls.LATE_DIMS, n_dims=lambda cls: cls.LATE_DIMS)
class _DeferredShape(EngineerProblem):
    """The constant a later subclass supplies is missing while decorating."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


class _LateShape(_DeferredShape):
    """Supplies the constant the base's callables read."""

    LATE_DIMS = 3


def test_callable_shape_that_cannot_resolve_yet_is_deferred() -> None:
    """A callable that raises at decoration is skipped, not fatal."""
    assert issubclass(_DeferredShape, EngineerBase)
    assert _LateShape().n_dims == 3
    assert _LateShape().lb.tolist() == [0.0, 0.0, 0.0]


class _WeightMixin(EngineerProblem):
    """Supplies both problem methods to a decorated leaf."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the weight sum."""
        return np.array([float(np.sum(x))])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return one always-feasible constraint."""
        return np.array([-1.0])


@define(name="Mixin leaf", bounds=[(0.0, 1.0)] * 2, n_cons=1, mixins=(_WeightMixin,))
class MixinLeaf(EngineerProblem):
    """No methods of its own; the mixin supplies both."""


@define(name="Override leaf", bounds=[(0.0, 1.0)] * 2, n_cons=1, mixins=_WeightMixin)
class OverrideLeaf(EngineerProblem):
    """Its own objectives beat the mixin's."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a doubled weight sum."""
        return np.array([2.0 * float(np.sum(x))])


def test_mixin_supplies_the_problem_methods() -> None:
    """A mixin's objectives and constraints are used by the decorated leaf."""
    problem = MixinLeaf()
    assert issubclass(MixinLeaf, _WeightMixin)
    assert problem.evaluate(np.array([1.0, 2.0])) == pytest.approx(3.0)


def test_class_body_methods_override_the_mixin() -> None:
    """The authored class comes before the mixin in the MRO."""
    problem = OverrideLeaf()
    assert problem.objectives(np.array([1.0, 2.0])) == pytest.approx(6.0)
    assert problem.constraints(np.array([1.0, 2.0])).tolist() == [-1.0]


@define(name="Shaped mixin", bounds=lambda cls: [(0.0, 1.0)] * cls.DIMS, n_dims=lambda cls: cls.DIMS)
class _ShapedMixin(EngineerProblem):
    """A shared private base whose callables read the leaf's ``DIMS``."""

    DIMS: ClassVar[int] = 2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


@define(name="Shaped leaf", mixins=(_ShapedMixin,))
class ShapedLeaf(EngineerProblem):
    """Only declares its own DIMS; the mixin computes the shape."""

    DIMS: ClassVar[int] = 3


def test_mixin_callable_shape_is_re_resolved_for_the_leaf() -> None:
    """The leaf inherits the mixin's callables and resolves them with its own DIMS."""
    authored = ShapedLeaf.__mro__[1]
    assert "_bounds" not in vars(authored)
    assert ShapedLeaf.__bases__[0] is authored
    assert ShapedLeaf.__bases__[1] is _ShapedMixin
    problem = ShapedLeaf()
    assert problem.n_dims == 3
    assert problem.lb.tolist() == [0.0, 0.0, 0.0]


@define(name="Middle base", mixins=(_ShapedMixin,))
class _MiddleBase(EngineerProblem):
    """A mixin that is itself mixin-built, like ``_IEEEThirtyBusProblem``."""

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return a constant constraint vector."""
        return np.zeros(0)


@define(name="Leaf of a mixin chain", mixins=(_MiddleBase,))
class ChainedLeaf(EngineerProblem):
    """A leaf over a mixin that already carries another mixin."""


def test_authored_class_comes_before_the_mixin_in_the_mro() -> None:
    """The bases are ``(authored, mixin, Engineer)``, in that order."""
    mro = ChainedLeaf.__mro__
    assert mro[1] is not ChainedLeaf
    assert mro[2] is _MiddleBase
    assert mro[-3:] == (EngineerBase, abc.ABC, object)
    assert mro.index(_MiddleBase) < mro.index(_ShapedMixin)


def test_mixin_must_be_a_class() -> None:
    """A non-class entry in ``mixins`` is rejected before the class is built."""
    with pytest.raises(TypeError, match=r"_BadMixin: mixin 42 is not a class"):

        @define(name="Bad mixin", bounds=[(0.0, 1.0)], mixins=(42,))  # type: ignore[arg-type]
        class _BadMixin(EngineerProblem):
            """Tries to mix in an integer."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


def test_mixins_argument_must_be_a_class_or_a_sequence() -> None:
    """Passing neither a class nor a sequence of classes is rejected."""
    with pytest.raises(TypeError, match="_NotASequence: mixins must be a class or a sequence of classes"):

        @define(name="Bad mixins", bounds=[(0.0, 1.0)], mixins=42)  # type: ignore[arg-type]
        class _NotASequence(EngineerProblem):
            """Tries to mix in an integer."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


def test_a_class_cannot_be_its_own_mixin() -> None:
    """``mixins=(Self,)`` would make the runtime ``type()`` call fail; it is rejected early."""

    class _SelfMixin(EngineerProblem):
        """Tries to be its own mixin."""

        def objectives(self, x: np.ndarray) -> np.ndarray:
            """Return a constant objective."""
            return np.zeros(1)

    with pytest.raises(TypeError, match="_SelfMixin: a class cannot be its own mixin"):
        define(name="Self", bounds=[(0.0, 1.0)], mixins=(_SelfMixin,))(_SelfMixin)


class _DuplicateMixin(EngineerProblem):
    """Supplies objectives and is named twice in the declaration."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.array([1.0])


@define(name="Deduplicated", bounds=[(0.0, 1.0)], mixins=(_DuplicateMixin, _DuplicateMixin))
class DeduplicatedProblem(EngineerProblem):
    """Lists the same mixin twice, which ``type()`` would reject."""


def test_duplicate_mixins_are_removed() -> None:
    """The repeated mixin appears once, so the class is built and usable."""
    assert sum(base is _DuplicateMixin for base in DeduplicatedProblem.__bases__) == 1
    assert EngineerProblem in DeduplicatedProblem.__mro__
    assert DeduplicatedProblem().objectives(np.zeros(1)).tolist() == [1.0]


def test_strict_validation_requires_an_objective() -> None:
    """A public problem must implement ``objectives`` or get it from a mixin."""
    with pytest.raises(ValueError, match="objectives must be implemented"):

        @define(name="No objective", bounds=[(0.0, 1.0)])
        class NoObjectiveProblem(EngineerProblem):
            """Declares a shape but implements nothing."""


@pytest.mark.parametrize(("overrides", "error", "fragment"), _STRICT_FAILURES)
def test_strict_validation_rejects_bad_declarations(overrides: dict[str, Any], error: type[Exception], fragment: str) -> None:
    """Each inconsistent declaration fails at decoration with its class label."""
    declaration: dict[str, Any] = {"name": "Strict", "bounds": [(0.0, 1.0)] * 2, **overrides}
    with pytest.raises(error, match=f"{_label('_StrictProblem')}{re.escape(fragment)}"):

        @define(**declaration)
        class _StrictProblem(EngineerProblem):
            """Contradicts its own declaration."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


def test_class_body_declarations_are_validated() -> None:
    """An invalid ``_name`` or ``_f_global`` written in the body is caught too."""
    with pytest.raises(TypeError, match=f"{_label('_BadBodyName')}name must be a string"):

        @define(bounds=[(0.0, 1.0)])
        class _BadBodyName(EngineerProblem):
            """Declares a non-string name in the body."""

            _name = 5  # type: ignore[assignment]

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)

    with pytest.raises(ValueError, match=f"{_label('_BadBodyOptimum')}f_global must be finite"):

        @define(bounds=[(0.0, 1.0)])
        class _BadBodyOptimum(EngineerProblem):
            """Declares an infinite optimum in the body."""

            _f_global = float("inf")

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


@pytest.mark.parametrize("strict", [True, False])
def test_bounds_length_mismatch_is_always_rejected(strict: bool) -> None:
    """The ``bounds``/``n_dims`` length check runs even with ``strict=False``."""
    with pytest.raises(ValueError, match="bounds has 2 entries but n_dims is 3"):

        @define(name="Still bad", bounds=[(0.0, 1.0)] * 2, n_dims=3, strict=strict)
        class _StillBad(EngineerProblem):
            """Contradictory declaration."""

            def objectives(self, x: np.ndarray) -> np.ndarray:
                """Return a constant objective."""
                return np.zeros(1)


@define(name="Loose", bounds=[(1.0, 0.0)], strict=False)
class _Loose(EngineerProblem):
    """Accepted only because a reversed box is not checked with ``strict=False``."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return a constant objective."""
        return np.zeros(1)


def test_strict_false_skips_the_extra_checks() -> None:
    """An inverted box is accepted when validation is relaxed."""
    assert _Loose().bounds == ((1.0, 0.0),)


def test_decorating_a_non_class_raises() -> None:
    """The decorator only accepts a class."""
    with pytest.raises(TypeError, match="@define needs a class, got int"):
        define(name="Not a class")(42)  # type: ignore[arg-type]


@define(name="Tuned", bounds=[(0.0, 1.0)], epsilon=1e-6, w=10.0, x_global=np.array([0.25]))
class _Tuned(EngineerProblem):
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
