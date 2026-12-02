"""Shared helpers and reference metadata for the CEC2020 (RWCO 2020) tests.

The metadata below is transcribed from the published benchmark (Table 4 of
Kumar et al. 2020, DOI 10.1016/j.swevo.2020.100693) and cross-checked against
the official evaluator, so the tests do not read their expectations from the
implementation they are checking.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

import enoppy.paper_based.rwco_2020 as rwco
from enoppy.engineer import EngineerBase

if TYPE_CHECKING:
    from collections.abc import Callable

#: Every canonical benchmark code, RC01..RC57.
ALL_RC: list[str] = [f"RC{i:02d}" for i in range(1, 58)]

#: Fixed seeds used whenever a test needs reproducible random solutions.
SEEDS: tuple[int, ...] = (1, 42, 2026)

#: rc -> (official name, decision variables, total constraints, best-known f).
#: Constraint counts follow the evaluator code, which is what the competition
#: measures; ``Cal_par.m`` disagrees for RC17, RC21 and RC31.
REFERENCE: dict[str, tuple[str, int, int, float]] = {
    "RC01": ("Heat Exchanger Network Design (case 1)", 9, 8, 189.3116),
    "RC02": ("Heat Exchanger Network Design (case 2)", 11, 9, 7049.037),
    "RC03": ("Optimal Operation of Alkylation Unit", 7, 14, -4529.1197),
    "RC04": ("Reactor Network Design", 6, 5, -0.3883),
    "RC05": ("Haverly's Pooling Problem", 9, 6, -400.0056),
    "RC06": ("Blending-Pooling-Separation Problem", 38, 32, 1.567),
    "RC07": ("Propane, Isobutane, n-Butane Nonsharp Separation", 48, 38, 1.8638),
    "RC08": ("Process Synthesis Problem (case 1)", 2, 2, 2.0),
    "RC09": ("Process Synthesis and Design Problem", 3, 2, 2.5577),
    "RC10": ("Process Flow Sheeting Problem", 3, 3, 1.0765),
    "RC11": ("Two-Reactor Problem", 7, 8, 99.2385),
    "RC12": ("Process Synthesis Problem (case 2)", 7, 9, 2.9248),
    "RC13": ("Process Design Problem", 5, 3, 26887.0),
    "RC14": ("Multi-Product Batch Plant", 10, 10, 53638.9427),
    "RC15": ("Weight Minimization of a Speed Reducer", 7, 11, 2994.4245),
    "RC16": ("Optimal Design of Industrial Refrigeration System", 14, 15, 0.0322),
    "RC17": ("Tension/Compression Spring Design (case 1)", 3, 4, 0.0127),
    "RC18": ("Pressure Vessel Design", 4, 4, 5885.3328),
    "RC19": ("Welded Beam Design", 4, 5, 1.6702),
    "RC20": ("Three-Bar Truss Design", 2, 3, 263.8958),
    "RC21": ("Multiple Disk Clutch Brake Design", 5, 8, 0.2352),
    "RC22": ("Planetary Gear Train Design Optimization", 9, 11, 0.5258),
    "RC23": ("Step-Cone Pulley Problem", 5, 11, 16.0699),
    "RC24": ("Robot Gripper Problem", 7, 7, 2.5288),
    "RC25": ("Hydro-Static Thrust Bearing Design", 4, 7, 1616.1198),
    "RC26": ("Four-Stage Gear Box Problem", 22, 86, 35.3592),
    "RC27": ("10-Bar Truss Design", 10, 3, 524.4508),
    "RC28": ("Rolling Element Bearing", 10, 9, 14614.1357),
    "RC29": ("Gas Transmission Compressor Design", 4, 1, 2964895.4173),
    "RC30": ("Tension/Compression Spring Design (case 2)", 3, 8, 2.6139),
    "RC31": ("Gear Train Design Problem", 4, 2, 0.0),
    "RC32": ("Himmelblau's Function (constrained)", 5, 6, -30665.5387),
    "RC33": ("Topology Optimization", 30, 30, 2.6393),
    "RC34": ("Optimal Sizing of Single-Phase DG (Phase Balancing)", 118, 108, 0.0),
    "RC35": ("Optimal Sizing of DG (Active Power Loss)", 153, 148, 0.08),
    "RC36": ("Optimal Sizing of DG and Capacitors (Reactive Power Loss)", 158, 148, 0.0477),
    "RC37": ("Optimal Power Flow (Min. Active Power Loss)", 126, 116, 0.0186),
    "RC38": ("Optimal Power Flow (Min. Fuel Cost)", 126, 116, 2.7139),
    "RC39": ("Optimal Power Flow (Active Power Loss and Fuel Cost)", 126, 116, 2.7516),
    "RC40": ("Microgrid Power Flow (Islanded Case)", 76, 76, 0.0),
    "RC41": ("Microgrid Power Flow (Grid-Connected Case)", 74, 74, 0.0),
    "RC42": ("Optimal Setting of Droop Controller (Active Power Loss)", 86, 76, 0.077),
    "RC43": ("Optimal Setting of Droop Controller (Reactive Power Loss)", 86, 76, 0.0798),
    "RC44": ("Wind Farm Layout Problem", 30, 91, -6273.1715),
    "RC45": ("SOPWM for 3-Level Inverters", 25, 25, 0.0307),
    "RC46": ("SOPWM for 5-Level Inverters", 25, 25, 0.0202),
    "RC47": ("SOPWM for 7-Level Inverters", 25, 25, 0.0128),
    "RC48": ("SOPWM for 9-Level Inverters", 30, 30, 0.0168),
    "RC49": ("SOPWM for 11-Level Inverters", 30, 30, 0.0093),
    "RC50": ("SOPWM for 13-Level Inverters", 30, 30, 0.0151),
    "RC51": ("Livestock Feed Ration - Beef Cattle (case 1)", 59, 15, 4550.8511),
    "RC52": ("Livestock Feed Ration - Beef Cattle (case 2)", 59, 15, 3348.9821),
    "RC53": ("Livestock Feed Ration - Beef Cattle (case 3)", 59, 15, 4997.6069),
    "RC54": ("Livestock Feed Ration - Beef Cattle (case 4)", 59, 15, 4240.5483),
    "RC55": ("Livestock Feed Ration - Dairy Cattle (case 1)", 64, 7, 6696.4145),
    "RC56": ("Livestock Feed Ration - Dairy Cattle (case 2)", 64, 7, 14746.58),
    "RC57": ("Livestock Feed Ration - Dairy Cattle (case 3)", 64, 7, 3213.2917),
}

#: Problems whose official evaluator can return non-finite values outside the
#: feasible region: log/division of out-of-range quantities (RC01, RC02), the
#: unbounded scalar minimization inside RC24, eigen-solver fallbacks (RC26,
#: RC27), a wire-diameter table edge (RC30), or power-flow residuals that
#: overflow for large normalized injections (RC35-RC43).
NONFINITE_OUTSIDE_FEASIBLE: frozenset[str] = frozenset({"RC01", "RC02", "RC24", "RC26", "RC27", "RC30", *[f"RC{i:02d}" for i in range(35, 44)]})


def make_problem(rc: str) -> EngineerBase:
    """Instantiate the problem registered under ``rc`` (``"RC01"`` ... ``"RC57"``)."""
    problem: EngineerBase = getattr(rwco, rc)()
    return problem


def random_point(problem: EngineerBase, seed: int) -> np.ndarray:
    """Return a reproducible random solution, repaired for discrete variables.

    Problems with integer variables override :meth:`Engineer.amend_position`, and
    the evaluator rounds internally, so the point is amended here as well; that
    makes random sampling comparable across implementations.
    """
    rng = np.random.default_rng(seed)
    x = np.asarray(rng.uniform(problem.lb, problem.ub), dtype=float)
    if type(problem).amend_position is not EngineerBase.amend_position:
        x = np.asarray(problem.amend_position(np.array(x, dtype=float), problem.lb, problem.ub), dtype=float)
    return x


def penalized_objective(problem: EngineerBase) -> Callable[[np.ndarray], float]:
    """Return a quadratic-penalty scalar objective suitable for a bounded solver.

    Non-finite candidates map to a large constant instead of poisoning the
    search, mirroring how a solver would treat an unrepairable point.
    """

    def objective(x: np.ndarray) -> float:
        x = np.asarray(x, dtype=float)
        objs = np.asarray(problem.objectives(x), dtype=float).ravel()
        cons = np.asarray(problem.constraints(x), dtype=float).ravel()
        if not np.all(np.isfinite(objs)) or not np.all(np.isfinite(cons)):
            return 1e30
        violation = float(np.sum(np.clip(cons, 0.0, None)))
        return float(objs[0]) + 1e10 * violation * violation

    return objective
