"""Checks for the formulation fixes, against published optima and the CEC2020 suite."""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
import pytest

from enoppy.paper_based import ihaoavoa_2022, moeosma_2023, pdo_2022, rwco_2020

if TYPE_CHECKING:
    from enoppy.engineer import EngineerBase


def _points(problem: EngineerBase, count: int = 100) -> np.ndarray:
    return np.random.default_rng(0).uniform(problem.lb, problem.ub, (count, problem.n_dims))


def test_speed_reducer_constraints_are_finite() -> None:
    """No constraint is NaN anywhere in the box."""
    problem = ihaoavoa_2022.SpeedReducerProblem()
    for x in _points(problem):
        assert np.isfinite(problem.constraints(x)).all()


def test_batch_plant_matches_cec2020_rc14() -> None:
    """Constraints and the first objective agree with CEC2020 RC14."""
    problem = moeosma_2023.MultiProductBatchPlantProblem()
    reference = rwco_2020.RC14()
    assert len(problem.lb) == problem.n_dims == 10
    for x in _points(problem):
        cons = problem.constraints(x)
        assert len(cons) == problem.n_cons == 10
        np.testing.assert_allclose(np.sort(cons), np.sort(reference.inequalities(x.copy())), rtol=1e-9, atol=1e-9)
        np.testing.assert_allclose(problem.objectives(x)[0], np.ravel(reference.objectives(x.copy()))[0], rtol=1e-9)


def test_reinforced_concrete_beam_published_optimum() -> None:
    """The published optimum is feasible and reproduces f = 359.208."""
    problem = pdo_2022.ReinforcedConcreateBeamProblem()
    x = np.array([2.0, 34.0, 8.5])  # index 2 is As = 6.32
    amended = problem.amend_position(x)
    assert (problem.constraints(amended) <= 1e-9).all()
    assert problem.evaluate(x)[0] == pytest.approx(359.208)


def test_welded_beam_published_optimum() -> None:
    """The published optimum is near-feasible with the shear constraint active."""
    problem = pdo_2022.WeldedBeamProblem()
    x = np.array([0.205730, 3.470489, 9.036624, 0.205730])
    cons = problem.constraints(x)
    assert len(cons) == problem.n_cons == 7
    assert (cons <= 1e-6).all()
    assert abs(cons[0]) < 0.1  # shear stress is active
    assert problem.objectives(x)[0] == pytest.approx(1.72486, abs=1e-4)


def test_spring_evaluate_does_not_mutate_its_input() -> None:
    """Repeated evaluation of one array gives the same result."""
    problem = moeosma_2023.SpringProblem()
    x = np.array([20.0, 5.0, 9.0])
    first = problem.evaluate(x)
    np.testing.assert_array_equal(x, [20.0, 5.0, 9.0])
    np.testing.assert_array_equal(problem.evaluate(x), first)
    assert np.isfinite(problem.constraints(problem.amend_position(x))).all()


def test_discrete_indices_decode_to_sorted_catalogue_values() -> None:
    """Baselines store decoded values, so pin the index-to-value step separately."""
    assert moeosma_2023.SpringProblem().amend_position(np.array([3.0, 5.0, 9.0]))[0] == 0.0105
    assert pdo_2022.ReinforcedConcreateBeamProblem().amend_position(np.array([2.0, 34.0, 8.5]))[0] == 6.32


def test_ihaoavoa_speed_reducer_published_optimum() -> None:
    """The IHAOAVOA paper's best solution reproduces its weight and is feasible."""
    problem = ihaoavoa_2022.SpeedReducerProblem()
    x = np.array([3.5, 0.7, 17, 7.3, 7.71532, 3.35021, 5.28665])
    assert problem.objectives(x)[0] == pytest.approx(2994.4711, abs=1e-2)
    assert (problem.constraints(x) <= 1e-5).all()


def test_ihaoavoa_welded_beam_published_optimum() -> None:
    """The IHAOAVOA paper's best solution reproduces its cost and is feasible."""
    problem = ihaoavoa_2022.WeldedBeamProblem()
    x = np.array([0.20573, 3.4705, 9.0366, 0.20573])
    assert problem.objectives(x)[0] == pytest.approx(1.7249, abs=1e-4)
    assert (problem.constraints(x) <= 1e-6).all()


def test_moeosma_speed_reducer_stress_limits() -> None:
    """g10 and g11 are the stresses minus 1100 and 850, as in the authors' code."""
    problem = moeosma_2023.SpeedReducerProblem()
    for x in _points(problem):
        cons = problem.constraints(x)
        assert cons[9] == pytest.approx(problem.objectives(x)[1] - 1100)
        shaft2 = np.sqrt((745 * x[4] / (x[1] * x[2])) ** 2 + 157.5e6) / (0.1 * x[6] ** 3)
        assert cons[10] == pytest.approx(shaft2 - 850)


def test_vibrating_platform_matches_authors_code() -> None:
    """Objectives equal a transcription of the MOEOSMA authors' MATLAB and are never NaN."""
    problem = moeosma_2023.VibratingPlatformProblem()
    for x in _points(problem):
        d1, d2, d3, b, length = x
        mu = 2 * b * (100 * d1 + 2770 * (d2 - d1) + 7780 * (d3 - d2))
        ei = (2 * b / 3) * (1.6 * d1**3 + 70 * (d2**3 - d1**3) + 200 * (d3**3 - d2**3))
        f1 = -np.pi / (2 * length**2) * np.sqrt(abs(ei / mu))
        f2 = 2 * b * length * (500 * d1 + 1500 * (d2 - d1) + 800 * (d3 - d2))
        np.testing.assert_allclose(problem.objectives(x), [f1, f2], rtol=1e-12)
        assert problem.constraints(x)[0] == pytest.approx(mu * length - 2800)


def test_pdo_speed_reducer_bounds() -> None:
    """The fifth bound is (7.3, 8.3)."""
    problem = pdo_2022.SpeedReducerProblem()
    assert (problem.lb[4], problem.ub[4]) == (7.3, 8.3)
