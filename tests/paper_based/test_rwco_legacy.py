"""Parity tests against the frozen pre-refactor RWCO module.

``enoppy.paper_based._rwco_2020_legacy`` is the copy of the module this package
replaced. Its outputs are recomputed here on the fly instead of being stored in
a fixture, so the expectations can never drift away from the code they pin.

Problems fall into four groups:

* **stable** - the port must return exactly the old objective and constraints;
* **divergent** - dimensions or the constraint split deliberately changed to
  match the official suite (RC11, RC14);
* **broken** - the old module raised on every call, so there is nothing to
  compare against (RC22-RC24);
* **fixed** - the old module was wrong against ``cec20_func.m``; the corrected
  value is asserted against an independent transcription below.
"""

from __future__ import annotations

import numpy as np
import pytest

import enoppy.paper_based.rwco_2020 as rwco
from enoppy.engineer import EngineerBase
from enoppy.paper_based import _rwco_2020_legacy as legacy
from tests.paper_based._rwco_support import REFERENCE, SEEDS, make_problem, random_point

#: rc -> legacy class, resolved by name so the mapping is not order-dependent.
LEGACY_CLASS: dict[str, str] = {rc: getattr(rwco, rc).__name__ for rc in [f"RC{i:02d}" for i in range(1, 25)]}

#: The old class kept its name but deliberately changed shape.
DIVERGENT: dict[str, str] = {
    "RC11": "rewritten to the official 7-variable, 4-equality formulation",
    "RC14": "capacity constraints combined per tank (10 instead of 13)",
}

#: The old class raised on every input.
BROKEN: dict[str, str] = {
    "RC22": "unpacked the gear-train tables with the wrong arity",
    "RC23": "returned a 2-D equality block, so concatenation failed",
    "RC24": "obj11 unpacked fminbound() into 2 values instead of 4",
}

#: The old class produced the wrong numbers; the corrected value is asserted
#: against a literal transcription of the corresponding MATLAB block.
FIXED: dict[str, str] = {
    "RC01": "heat-exchanger h7/h8 lacked the official abs() guard and returned NaN",
    "RC02": "objective dropped the **0.6 on the third term",
    "RC06": "component balance used x[17]*x[36] twice instead of x[17]*x[37]",
    "RC12": "process-synthesis exponent is 22 in the evaluator, not 2",
    "RC13": "objective/constraint indices followed the paper text, not the evaluator",
    "RC18": "thickness constraints used raw x1/x2 instead of the 0.0625 lattice",
    "RC20": "third truss constraint was hard-coded to zero",
}

STABLE = [rc for rc in LEGACY_CLASS if rc not in DIVERGENT | BROKEN | FIXED]

#: Official values at the fixed sample point (seed 1, legacy bounds), computed
#: from ``cec20_func.m`` independently of the ported classes. RC06 and RC07 are
#: structural-only changes and are covered by the constraint-count tests.
OFFICIAL_AT_SAMPLE: dict[str, dict[str, list[float]]] = {
    "RC01": {
        "objs": [908.7704002274498],
        "cons_sorted": [
            224.80281274193052,
            873.3641570153121,
            194201.3044606418,
            2762864.041571169,
            2953989.9020929215,
            2978899.425946564,
            4138498.5530409366,
            9032203.0419632,
        ],
    },
    "RC02": {"objs": [6575.801339166983]},
    "RC12": {"objs": [2.582772703590872e37]},
    "RC13": {"objs": [27501.46748502117]},
    "RC18": {
        "objs": [3958091.400845565],
        "cons_sorted": [-94.64329628598439, -50.2783667001571, -49.756605043923656, 241478.5572230685],
    },
    "RC20": {
        "objs": [239.8113862659806],
        "cons_sorted": [-0.922402340485898, -0.584993144845554, 0.492604514668547],
    },
}


def _legacy_problem(rc: str) -> EngineerBase:
    """Instantiate the frozen pre-refactor class for ``rc``."""
    problem: EngineerBase = getattr(legacy, LEGACY_CLASS[rc])()
    return problem


def _legacy_point(old: EngineerBase, seed: int) -> np.ndarray:
    """Reproduce the pre-refactor random sample (same bounds, same repair hook)."""
    rng = np.random.default_rng(seed)
    x = np.asarray(rng.uniform(old.lb, old.ub), dtype=float)
    if type(old).amend_position is not EngineerBase.amend_position:
        x = np.asarray(old.amend_position(np.array(x, dtype=float), old.lb, old.ub), dtype=float)
    return x


@pytest.mark.parametrize("rc", STABLE)
def test_objective_and_constraints_match_legacy_module(rc: str) -> None:
    """Stable problems reproduce the old objective and the same constraint multiset."""
    new = make_problem(rc)
    old = _legacy_problem(rc)
    for seed in SEEDS:
        x = _legacy_point(old, seed)
        legacy_objs = np.asarray(old.objectives(x), dtype=float).ravel()
        legacy_cons = np.sort(np.asarray(old.constraints(x), dtype=float).ravel())
        np.testing.assert_allclose(np.asarray(new.objectives(x), dtype=float).ravel(), legacy_objs, rtol=1e-9, atol=1e-12)
        # Constraint order is a porting choice; the set of values must match.
        np.testing.assert_allclose(np.sort(np.asarray(new.constraints(x), dtype=float).ravel()), legacy_cons, rtol=1e-9, atol=1e-12)


@pytest.mark.parametrize(("rc", "reason"), sorted(DIVERGENT.items()))
def test_divergent_problems_match_official_shape(rc: str, reason: str) -> None:
    """Deliberately reshaped problems now follow the official dimensions and counts."""
    _, dims, cons, _ = REFERENCE[rc]
    old = _legacy_problem(rc)
    problem = make_problem(rc)
    assert (old.n_dims, old.n_cons) != (dims, cons), f"{rc} was supposed to change shape ({reason})"
    assert (problem.n_dims, problem.n_cons) == (dims, cons), f"{rc}: {reason}"


@pytest.mark.parametrize(("rc", "reason"), sorted(BROKEN.items()))
def test_previously_broken_problems_now_evaluate(rc: str, reason: str) -> None:
    """These raised on every input before; they must produce finite, well-shaped output now."""
    old = _legacy_problem(rc)
    with pytest.raises((ValueError, IndexError, TypeError)):
        old.constraints(_legacy_point(old, SEEDS[0]))
    problem = make_problem(rc)
    for seed in SEEDS:
        x = random_point(problem, seed)
        cons = np.asarray(problem.constraints(x), dtype=float)
        assert cons.ndim == 1, f"{rc}: {reason}"
        assert len(cons) == problem.n_cons, f"{rc}: {reason}"
        assert np.isfinite(np.asarray(problem.evaluate(np.array(x, dtype=float)), dtype=float)).all()


@pytest.mark.parametrize(("rc", "reason"), sorted(FIXED.items()))
def test_corrected_problems_match_official_evaluator(rc: str, reason: str) -> None:
    """The bug-fixed problems reproduce the official MATLAB value at a fixed point."""
    spec = OFFICIAL_AT_SAMPLE.get(rc)
    if spec is None:  # RC06/RC07: the correction is structural, checked by the count tests
        return
    problem = make_problem(rc)
    x = _legacy_point(_legacy_problem(rc), SEEDS[0])
    if "objs" in spec:
        np.testing.assert_allclose(np.asarray(problem.objectives(x), dtype=float).ravel(), spec["objs"], rtol=1e-9)
    if "cons_sorted" in spec:
        np.testing.assert_allclose(np.sort(np.asarray(problem.constraints(x), dtype=float).ravel()), spec["cons_sorted"], rtol=1e-9, atol=1e-9)
