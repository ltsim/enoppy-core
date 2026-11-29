"""Structural and numerical checks for the full RWCO 2020 (CEC2020) suite.

Validates all 57 problems against the published metadata without depending on a
MATLAB install: dimensions, constraint counts, bounds, determinism and alias
identity. Random solutions in these non-convex suites are almost always
infeasible, so finiteness is asserted only where the formula is guaranteed to
be finite; elsewhere the constraint vector must at least stay structurally
aligned with the declared size.
"""

from __future__ import annotations

import numpy as np
import pytest

import enoppy.paper_based.rwco_2020 as rwco
from enoppy.engineer import Engineer
from enoppy.paper_based.rwco_2020 import chemical, electronics, livestock, mechanical, power, synthesis
from tests.paper_based._rwco_support import ALL_RC, NONFINITE_OUTSIDE_FEASIBLE, REFERENCE, make_problem, random_point

SAMPLE_SEED = 1234


@pytest.mark.parametrize("rc", ALL_RC)
def test_alias_resolves_to_an_engineer(rc: str) -> None:
    """Every RC01-RC57 name resolves to an Engineer subclass."""
    assert issubclass(getattr(rwco, rc), Engineer), f"{rc} is not an Engineer problem"


def test_public_exports_complete() -> None:
    """The package surface lists every problem."""
    assert len(rwco.__all__) >= 57
    for rc in ALL_RC:
        assert rc in rwco.__all__


@pytest.mark.parametrize("rc", ALL_RC)
def test_metadata_matches_reference(rc: str) -> None:
    """Dimensions, constraint count and published optimum match the benchmark."""
    name, dims, cons, f_best = REFERENCE[rc]
    problem = make_problem(rc)
    assert problem.n_dims == dims, f"{rc} ({name}) dims {problem.n_dims} != {dims}"
    assert problem.n_objs == 1, f"{rc} must be single-objective"
    assert problem.n_cons == cons, f"{rc} ({name}) cons {problem.n_cons} != {cons}"
    assert problem.f_global == pytest.approx(f_best, rel=0, abs=1e-4), f"{rc} f_global mismatch"


@pytest.mark.parametrize("rc", ALL_RC)
def test_bounds_shape_and_ordering(rc: str) -> None:
    """Bounds are one finite (lower, upper) pair per decision variable."""
    problem = make_problem(rc)
    bounds = np.asarray(problem.bounds, dtype=float)
    assert bounds.shape == (problem.n_dims, 2)
    assert np.isfinite(bounds).all()
    assert (bounds[:, 0] < bounds[:, 1]).all(), f"{rc} has an inverted or degenerate bound"
    np.testing.assert_allclose(problem.lb, bounds[:, 0])
    np.testing.assert_allclose(problem.ub, bounds[:, 1])


@pytest.mark.parametrize("rc", ALL_RC)
def test_create_solution_respects_bounds(rc: str) -> None:
    """Random solutions stay inside the declared search range."""
    problem = make_problem(rc)
    state = np.random.get_state()
    try:
        np.random.seed(7)
        for _ in range(3):
            x = np.asarray(problem.create_solution(), dtype=float)
            assert len(x) == problem.n_dims
            assert (x >= problem.lb - 1e-9).all()
            assert (x <= problem.ub + 1e-9).all()
    finally:
        np.random.set_state(state)


@pytest.mark.parametrize("rc", ALL_RC)
def test_constraint_vector_is_aligned_with_declared_size(rc: str) -> None:
    """get_cons returns exactly n_cons values in a 1-D vector."""
    problem = make_problem(rc)
    x = random_point(problem, SAMPLE_SEED)
    objs = np.asarray(problem.get_objs(x), dtype=float).ravel()
    cons = np.asarray(problem.get_cons(x), dtype=float)
    assert objs.size == problem.n_objs
    assert cons.ndim == 1, f"{rc} returned a {cons.ndim}-D constraint vector"
    assert len(cons) == problem.n_cons, f"{rc} declared {problem.n_cons} constraints, got {len(cons)}"


@pytest.mark.parametrize("rc", sorted(set(ALL_RC) - NONFINITE_OUTSIDE_FEASIBLE))
def test_values_finite_for_typical_solutions(rc: str) -> None:
    """Outside the known pathological problems, random points produce finite values."""
    problem = make_problem(rc)
    x = random_point(problem, SAMPLE_SEED)
    assert np.isfinite(np.asarray(problem.get_objs(x), dtype=float)).all(), f"{rc} non-finite objective"
    assert np.isfinite(np.asarray(problem.get_cons(x), dtype=float)).all(), f"{rc} non-finite constraint"
    assert np.isfinite(np.asarray(problem.evaluate(np.array(x, dtype=float)), dtype=float)).all(), f"{rc} non-finite fitness"


@pytest.mark.parametrize("rc", sorted(NONFINITE_OUTSIDE_FEASIBLE))
def test_pathological_problems_stay_deterministic(rc: str) -> None:
    """Problems that can go non-finite outside their feasible region still repeat exactly."""
    problem = make_problem(rc)
    x = random_point(problem, SAMPLE_SEED)
    first = np.asarray(problem.evaluate(np.array(x, dtype=float)), dtype=float)
    second = np.asarray(problem.evaluate(np.array(x, dtype=float)), dtype=float)
    assert np.array_equal(first, second, equal_nan=True), f"{rc} evaluate is not deterministic"


@pytest.mark.parametrize("rc", ALL_RC)
def test_evaluate_counts_and_call_alias(rc: str) -> None:
    """Evaluating bumps n_fe and ``problem(x)`` equals ``problem.evaluate(x)``."""
    problem = make_problem(rc)
    x = np.array(random_point(problem, SAMPLE_SEED), dtype=float)
    before = problem.n_fe
    value = np.asarray(problem.evaluate(x.copy()), dtype=float).ravel()
    assert problem.n_fe == before + 1
    assert value.size == problem.n_objs
    np.testing.assert_array_equal(np.asarray(problem(x.copy()), dtype=float).ravel(), value)


@pytest.mark.parametrize("rc", ALL_RC)
def test_wrong_dimension_is_rejected(rc: str) -> None:
    """check_solution guards against vectors of the wrong length."""
    problem = make_problem(rc)
    with pytest.raises(ValueError, match="length of solution"):
        problem.check_solution(np.zeros(problem.n_dims + 1))


def test_aliases_point_at_descriptive_classes() -> None:
    """RC names and human names are the same objects, not duplicates."""
    assert rwco.RC01 is rwco.HeatExchangerNetworkDesignCase1Problem
    assert rwco.RC25 is rwco.HydrostaticThrustBearingDesignProblem
    assert rwco.RC44 is rwco.WindFarmLayoutProblem
    assert rwco.RC57 is rwco.LivestockFeedRationDairyCattleCase3Problem


def test_no_duplicate_classes_across_areas() -> None:
    """Each RC alias resolves to a distinct class object."""
    targets = [getattr(rwco, rc) for rc in ALL_RC]
    assert len({id(t) for t in targets}) == len(targets)


def test_area_modules_do_not_shadow_each_other() -> None:
    """No two area modules export the same class object under different names."""
    seen: dict[int, str] = {}
    for module in (chemical, electronics, livestock, mechanical, power, synthesis):
        for name, obj in vars(module).items():
            if isinstance(obj, type) and obj.__module__ == module.__name__:
                if id(obj) in seen:
                    msg = f"{module.__name__}.{name} duplicates {seen[id(obj)]}"
                    raise AssertionError(msg)
                seen[id(obj)] = f"{module.__name__}.{name}"
