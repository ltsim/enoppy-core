"""Structural and numerical checks for the full RWCO 2020 (CEC2020) suite.

Validates all 57 problems against the official benchmark metadata
(``cec20_func.m`` / ``Cal_par.m``, Kumar et al. 2020) without depending on a
MATLAB install: shape, bounds, constraint counts, determinism and alias
identity. Random solutions in these non-convex suites are almost always
infeasible, so finiteness is asserted only where the formula is guaranteed to
be finite; NaN/inf elsewhere must be *structurally* aligned (see
``test_constraint_vector_is_aligned_with_objective_width``).
"""

from __future__ import annotations

import numpy as np
import pytest

import enoppy.paper_based.rwco_2020 as rwco
from enoppy.engineer import Engineer
from tests.fixtures.rwco import OFFICIAL_REFERENCE

ALL_RC = [f"RC{i:02d}" for i in range(1, 58)]

#: Problems whose official evaluator can return non-finite values outside the
#: feasible region (log/division of out-of-range quantities, unbounded scalar
#: minimization inside RC24, eigen-solver fallbacks in RC27), or whose power-flow
#: residuals overflow for large normalized injections (RC35-RC43).
NONFINITE_OUTSIDE_FEASIBLE = {"RC01", "RC02", "RC24", "RC26", "RC27", "RC30", "RC35", "RC36", "RC37", "RC38", "RC39", "RC40", "RC41", "RC42", "RC43"}


def _problem(rc: str):
    return getattr(rwco, rc)()


def _sample(rc: str, seed: int = 1234, n: int = 5) -> np.ndarray:
    problem = _problem(rc)
    rng = np.random.default_rng(seed)
    x = rng.uniform(problem.lb, problem.ub)
    if type(problem).amend_position is not Engineer.amend_position:
        x = np.asarray(problem.amend_position(np.array(x, dtype=float), problem.lb, problem.ub), dtype=float)
    return np.atleast_2d(x)


@pytest.mark.parametrize("rc", ALL_RC)
def test_package_exposes_all_57_problems(rc: str) -> None:
    """Every RC01-RC57 name resolves to an Engineer subclass."""
    from enoppy.engineer import Engineer

    cls = getattr(rwco, rc)
    assert issubclass(cls, Engineer), f"{rc} is not an Engineer problem"


def test_public_exports_complete() -> None:
    """The package surface lists every problem at least once."""
    assert len(rwco.__all__) >= 57
    for rc in ALL_RC:
        assert rc in rwco.__all__


@pytest.mark.parametrize("rc", ALL_RC)
def test_metadata_matches_official_reference(rc: str) -> None:
    """Dimensions and total constraint counts match the published suite."""
    reference = OFFICIAL_REFERENCE["problems"][rc]
    problem = _problem(rc)
    assert problem.n_dims == reference["dims"], f"{rc} dims {problem.n_dims} != official {reference['dims']}"
    assert problem.n_objs == 1, f"{rc} must be single-objective in the CEC2020 suite"
    assert problem.n_cons == reference["cons"], f"{rc} cons {problem.n_cons} != official {reference['cons']}"
    assert problem.f_global == pytest.approx(reference["f_best"], rel=0, abs=1e-4), f"{rc} f_global mismatch"


@pytest.mark.parametrize("rc", ALL_RC)
def test_bounds_shape_and_ordering(rc: str) -> None:
    """Bounds are one finite (lower, upper) pair per decision variable."""
    problem = _problem(rc)
    bounds = np.asarray(problem.bounds, dtype=float)
    assert bounds.shape == (problem.n_dims, 2)
    assert np.isfinite(bounds).all()
    assert (bounds[:, 0] < bounds[:, 1]).all(), f"{rc} has an inverted or degenerate bound"
    np.testing.assert_allclose(problem.lb, bounds[:, 0])
    np.testing.assert_allclose(problem.ub, bounds[:, 1])


@pytest.mark.parametrize("rc", ALL_RC)
def test_create_solution_respects_bounds(rc: str) -> None:
    """Random solutions stay inside the declared search range."""
    problem = _problem(rc)
    state = np.random.get_state()
    try:
        np.random.seed(7)
        for _ in range(3):
            x = np.asarray(problem.create_solution(), dtype=float)
            assert len(x) == problem.n_dims
            assert (x >= problem.lb - 1e-9).all() and (x <= problem.ub + 1e-9).all()
    finally:
        np.random.set_state(state)


@pytest.mark.parametrize("rc", ALL_RC)
def test_constraint_vector_is_aligned_with_declared_size(rc: str) -> None:
    """get_cons returns exactly n_cons values (1-D) for a solution in the box."""
    problem = _problem(rc)
    for x in _sample(rc):
        objs = np.asarray(problem.get_objs(x), dtype=float).ravel()
        cons = np.asarray(problem.get_cons(x), dtype=float)
        assert objs.size == problem.n_objs
        assert cons.ndim == 1, f"{rc} returned a {cons.ndim}-D constraint vector"
        assert len(cons) == problem.n_cons, f"{rc} declared {problem.n_cons} constraints, got {len(cons)}"


@pytest.mark.parametrize("rc", sorted(set(ALL_RC) - NONFINITE_OUTSIDE_FEASIBLE))
def test_values_finite_for_typical_solutions(rc: str) -> None:
    """Outside the known pathological problems, random points produce finite values."""
    problem = _problem(rc)
    for x in _sample(rc):
        objs = np.asarray(problem.get_objs(x), dtype=float)
        cons = np.asarray(problem.get_cons(x), dtype=float)
        value = np.asarray(problem.evaluate(x), dtype=float)
        assert np.isfinite(objs).all(), f"{rc} produced a non-finite objective"
        assert np.isfinite(cons).all(), f"{rc} produced a non-finite constraint value"
        assert np.isfinite(value).all(), f"{rc} produced a non-fitness value"


@pytest.mark.parametrize("rc", sorted(NONFINITE_OUTSIDE_FEASIBLE))
def test_pathological_problems_stay_deterministic(rc: str) -> None:
    """Problems that can go non-finite outside their feasible region still repeat bit-for-bit."""
    problem = _problem(rc)
    for x in _sample(rc):
        first = np.asarray(problem.evaluate(x), dtype=float)
        second = np.asarray(problem.evaluate(x), dtype=float)
        assert np.array_equal(first, second, equal_nan=True), f"{rc} evaluate is not deterministic"


@pytest.mark.parametrize("rc", ALL_RC)
def test_evaluate_counts_and_aliases_call(rc: str) -> None:
    """Evaluating bumps n_fe and calling the object equals evaluating it."""
    problem = _problem(rc)
    x = _sample(rc)[0]
    before = problem.n_fe
    value = np.asarray(problem.evaluate(np.array(x, dtype=float)), dtype=float).ravel()
    assert problem.n_fe == before + 1
    assert value.size == problem.n_objs
    np.testing.assert_allclose(np.asarray(problem(np.array(x, dtype=float)), dtype=float).ravel(), value, rtol=0, atol=0)


@pytest.mark.parametrize("rc", ALL_RC)
def test_wrong_dimension_is_rejected(rc: str) -> None:
    """check_solution guards against vectors of the wrong length."""
    problem = _problem(rc)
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
    from enoppy.paper_based.rwco_2020 import chemical, electronics, livestock, mechanical, power, synthesis

    seen: dict[int, str] = {}
    for module in (chemical, electronics, livestock, mechanical, power, synthesis):
        for name, obj in vars(module).items():
            if isinstance(obj, type) and obj.__module__ == module.__name__:
                if id(obj) in seen:
                    raise AssertionError(f"{module.__name__}.{name} duplicates {seen[id(obj)]}")
                seen[id(obj)] = f"{module.__name__}.{name}"
