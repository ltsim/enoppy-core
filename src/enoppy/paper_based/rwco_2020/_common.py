"""Shared metadata and helpers for the RWCO 2020 (CEC2020) benchmark suite.

Source of truth: the official competition code ``cec20_func.m`` / ``Cal_par.m``
from https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(Kumar et al., Swarm and Evolutionary Computation 56:100693, 2020).

Constraint counts follow the evaluator code, not ``Cal_par.m``: the official
metadata disagrees with the code for a few problems (e.g. RC17 declares 3
inequalities but computes 4; RC21 declares 7 but computes 8). The code is what
the competition evaluates, so it wins.
"""

from __future__ import annotations

from importlib import resources
from typing import Any

import numpy as np

#: rc -> (problem name, decision variables D, total constraints g+h)
RC_META: dict[int, tuple[str, int, int]] = {
    # Industrial Chemical Processes
    1: ("Heat Exchanger Network Design (case 1)", 9, 8),
    2: ("Heat Exchanger Network Design (case 2)", 11, 9),
    3: ("Optimal Operation of Alkylation Unit", 7, 14),
    4: ("Reactor Network Design", 6, 5),
    5: ("Haverly's Pooling Problem", 9, 6),
    6: ("Blending-Pooling-Separation Problem", 38, 32),
    7: ("Propane, Isobutane, n-Butane Nonsharp Separation", 48, 38),
    # Process Synthesis and Design
    8: ("Process Synthesis Problem (case 1)", 2, 2),
    9: ("Process Synthesis and Design Problem", 3, 2),
    10: ("Process Flow Sheeting Problem", 3, 3),
    11: ("Two-Reactor Problem", 7, 8),
    12: ("Process Synthesis Problem (case 2)", 7, 9),
    13: ("Process Design Problem", 5, 3),
    14: ("Multi-Product Batch Plant", 10, 10),
    # Mechanical Engineering
    15: ("Weight Minimization of a Speed Reducer", 7, 11),
    16: ("Optimal Design of Industrial Refrigeration System", 14, 15),
    17: ("Tension/Compression Spring Design (case 1)", 3, 4),
    18: ("Pressure Vessel Design", 4, 4),
    19: ("Welded Beam Design", 4, 5),
    20: ("Three-Bar Truss Design", 2, 3),
    21: ("Multiple Disk Clutch Brake Design", 5, 8),
    22: ("Planetary Gear Train Design Optimization", 9, 11),
    23: ("Step-Cone Pulley Problem", 5, 11),
    24: ("Robot Gripper Problem", 7, 7),
    25: ("Hydro-Static Thrust Bearing Design", 4, 7),
    26: ("Four-Stage Gear Box Problem", 22, 86),
    27: ("10-Bar Truss Design", 10, 3),
    28: ("Rolling Element Bearing", 10, 9),
    29: ("Gas Transmission Compressor Design", 4, 1),
    30: ("Tension/Compression Spring Design (case 2)", 3, 8),
    31: ("Gear Train Design Problem", 4, 2),
    32: ("Himmelblau's Function (constrained)", 5, 6),
    33: ("Topology Optimization", 30, 30),
    # Power Systems
    34: ("Optimal Sizing of Single-Phase DG (Phase Balancing)", 118, 108),
    35: ("Optimal Sizing of DG (Active Power Loss)", 153, 148),
    36: ("Optimal Sizing of DG and Capacitors (Reactive Power Loss)", 158, 148),
    37: ("Optimal Power Flow (Min. Active Power Loss)", 126, 116),
    38: ("Optimal Power Flow (Min. Fuel Cost)", 126, 116),
    39: ("Optimal Power Flow (Active Power Loss and Fuel Cost)", 126, 116),
    40: ("Microgrid Power Flow (Islanded Case)", 76, 76),
    41: ("Microgrid Power Flow (Grid-Connected Case)", 74, 74),
    42: ("Optimal Setting of Droop Controller (Active Power Loss)", 86, 76),
    43: ("Optimal Setting of Droop Controller (Reactive Power Loss)", 86, 76),
    44: ("Wind Farm Layout Problem", 30, 91),
    # Power Electronics
    45: ("SOPWM for 3-Level Inverters", 25, 25),
    46: ("SOPWM for 5-Level Inverters", 25, 25),
    47: ("SOPWM for 7-Level Inverters", 25, 25),
    48: ("SOPWM for 9-Level Inverters", 30, 30),
    49: ("SOPWM for 11-Level Inverters", 30, 30),
    50: ("SOPWM for 13-Level Inverters", 30, 30),
    # Livestock Feed Ration Optimization
    51: ("Livestock Feed Ration - Beef Cattle (case 1)", 59, 15),
    52: ("Livestock Feed Ration - Beef Cattle (case 2)", 59, 15),
    53: ("Livestock Feed Ration - Beef Cattle (case 3)", 59, 15),
    54: ("Livestock Feed Ration - Beef Cattle (case 4)", 59, 15),
    55: ("Livestock Feed Ration - Dairy Cattle (case 1)", 64, 7),
    56: ("Livestock Feed Ration - Dairy Cattle (case 2)", 64, 7),
    57: ("Livestock Feed Ration - Dairy Cattle (case 3)", 64, 7),
}

#: rc -> best known objective value f(x*) from the original paper's Table 4.
F_GLOBAL: dict[int, float] = {
    1: 189.3116,
    2: 7049.0370,
    3: -4529.1197,  # Optimal Operation of Alkylation Unit
    4: -0.3883,  # Reactor Network Design
    5: -400.0056,  # Haverly's Pooling Problem
    6: 1.5670,  # Blending-Pooling-Separation Problem
    7: 1.8638,  # Propane/Isobutane/n-Butane Nonsharp Separation
    8: 2.0000,
    9: 2.5577,
    10: 1.0765,
    11: 99.2385,
    12: 2.9248,
    13: 26887.0000,
    14: 53638.9427,
    15: 2994.4245,
    16: 0.0322,
    17: 0.0127,
    18: 5885.3328,
    19: 1.6702,
    20: 263.8958,
    21: 0.2352,
    22: 0.5258,
    23: 16.0699,
    24: 2.5288,
    25: 1616.1198,
    26: 35.3592,
    27: 524.4508,
    28: 14614.1357,
    29: 2964895.4173,
    30: 2.6139,
    31: 0.0000,
    32: -30665.5387,
    33: 2.6393,
    34: 0.0000,
    35: 0.0800,
    36: 0.0477,
    37: 0.0186,
    38: 2.7139,
    39: 2.7516,
    40: 0.0000,
    41: 0.0000,
    42: 0.0770,
    43: 0.0798,
    44: -6273.1715,
    45: 0.0307,
    46: 0.0202,
    47: 0.0128,
    48: 0.0168,
    49: 0.0093,
    50: 0.0151,
    51: 4550.8511,
    52: 3348.9821,
    53: 4997.6069,
    54: 4240.5483,
    55: 6696.4145,
    56: 14746.5800,
    57: 3213.2917,
}


def load_data(name: str) -> np.ndarray:
    """Load one of the official CEC2020 input tables (comma-separated CSV)."""
    path = resources.files("enoppy.paper_based.rwco_2020.data").joinpath(name)
    with resources.as_file(path) as local:
        return np.loadtxt(local, delimiter=",")


def equality_as_inequality(h_values: Any, epsilon: float = 1e-4) -> np.ndarray:
    """Fold equality constraints into the ``g(x) <= 0`` convention.

    Mirrors the benchmark rule ``|h(x)| - eps <= 0`` with ``eps = 1e-4``.
    """
    return np.abs(np.asarray(h_values, dtype=float)) - epsilon


def as_float(x: np.ndarray | list[float]) -> np.ndarray:
    """Return ``x`` as a 1-D float array, never a view of the caller's data."""
    return np.atleast_1d(np.asarray(x, dtype=float)).copy()


def sanitize_nonfinite(value: np.ndarray | float) -> np.ndarray:
    """Replace non-finite entries with 1e4 (MATLAB guards ``imag(...) ~= 0``)."""
    value = np.atleast_1d(np.asarray(value, dtype=float)).ravel()
    return np.where(np.isfinite(value), value, 1e4)
