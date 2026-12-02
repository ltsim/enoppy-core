"""RC44 — Wind Farm Layout Problem (RWCO 2020).

Fifteen turbines of rotor radius 40 m placed inside the square ``[40, 1960]^2``; minimizing
the objective maximizes the expected annual production under a 24-sector Weibull wind rose
with Jensen wake deficits, subject to 91 pairwise minimum-separation inequalities.

Quirk of the official code, reproduced faithfully: the pair-wise separation loop drops the
last turbine, yielding 91 of the 105 distance constraints it describes.

Ported from ``cec20_func.m`` (``prob_k == 44``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

# --- Constants of the MATLAB block, verbatim --------------------------------
#: Sector width in degrees; ``interval_num = fix(360 / interval)`` gives 24 sectors.
_WF_INTERVAL = 15.0
_WF_INTERVAL_NUM = int(360 // _WF_INTERVAL)
_WF_CUT_IN = 3.5
_WF_RATED = 14.0
_WF_CUT_OUT = 25.0
_WF_RADIUS = 40.0
#: Thrust coefficient and the resulting wake deficit amplitude ``a = 1 - sqrt(1 - CT)``.
_WF_CT = 0.8
_WF_A = 1.0 - np.sqrt(1.0 - _WF_CT)
_WF_KAPPA = 0.01
_WF_TURBINES = 15
#: Weibull shape ``k`` of every sector: MATLAB assigns ``k(1:interval_num) = 2``.
_WF_WEIBULL_K = 2.0
_WF_SPEED_STEP = 0.3
#: Wind-speed bins between cut-in and rated speed (MATLAB ``n_ws = (rated - cut_in) / 0.3``).
_WF_N_WS = int((_WF_RATED - _WF_CUT_IN) / _WF_SPEED_STEP)
_WF_CATEGORIES: Final[np.ndarray] = Static[np.array([7, 5, 5, 5, 5, 4, 5, 6, 7, 7, 8, 9.5, 10, 8.5, 8.5, 6.5, 4.6, 2.6, 8, 5, 6.4, 5.2, 4.5, 3.9], dtype=float)]
#: Energy weight of each of the 24 direction sectors (1-based sector 1 first).
_WF_FREQUENCIES: Final[np.ndarray] = Static[
    [
        0.0003,
        0.0072,
        0.0237,
        0.0242,
        0.0222,
        0.0301,
        0.0397,
        0.0268,
        0.0626,
        0.0801,
        0.1025,
        0.1445,
        0.1909,
        0.1162,
        0.0793,
        0.0082,
        0.0041,
        0.0008,
        0.001,
        0.0005,
        0.0013,
        0.0031,
        0.0085,
        0.0222,
    ]
]

_WF_J: Final[np.ndarray] = Static[np.arange(1, _WF_N_WS + 1, dtype=float)]
_WF_V1: Final[np.ndarray] = Static[_WF_CUT_IN + (_WF_J - 1) * _WF_SPEED_STEP]
_WF_V2: Final[np.ndarray] = Static[_WF_CUT_IN + _WF_J * _WF_SPEED_STEP]
_WF_CURVE: Final[np.ndarray] = Static[1500.0 * np.exp((_WF_V1 + _WF_V2) / 2.0 - 7.5) / (5.0 + np.exp((_WF_V1 + _WF_V2) / 2.0 - 7.5))]


def _wind_wake_deficit(coordinate: np.ndarray) -> np.ndarray:
    """Compute the expected turbine outputs for every direction sector, MATLAB ``Fitness(..., 'origin')``.

    For each of the 24 sectors (centred on ``(i - 0.5) * 15`` degrees) the deficit
    of every turbine is the
    root-sum-square of the velocity deficits cast onto it by all upstream
    turbines (Jensen's model), and its output is integrated over the wind-speed
    bins of that sector.

    Parameters
    ----------
    coordinate : np.ndarray
        Flat ``[x1, y1, x2, y2, ...]`` layout of the 15 turbines.

    Returns
    -------
    np.ndarray
        Energy produced per direction sector, summed over the turbines.
    """
    xs = np.asarray(coordinate, dtype=float)[0::2]
    ys = np.asarray(coordinate, dtype=float)[1::2]
    different = ~np.eye(_WF_TURBINES, dtype=bool)
    total = np.zeros(len(_WF_CATEGORIES), dtype=float)
    for i in range(_WF_INTERVAL_NUM):
        theta = np.radians((i + 0.5) * _WF_INTERVAL)
        cos_t, sin_t = np.cos(theta), np.sin(theta)
        tijx = xs[None, :] - xs[:, None]
        tijy = ys[None, :] - ys[:, None]
        dij = cos_t * tijx + sin_t * tijy
        lij = np.sqrt(np.maximum(tijx**2 + tijy**2 - dij**2, 0.0))
        affected = different & (dij > 0.0) & (dij * _WF_KAPPA + _WF_RADIUS > lij - _WF_RADIUS)
        den = np.where(affected, 1.0 + _WF_KAPPA * dij / _WF_RADIUS, 1.0)
        deficit = np.where(affected, _WF_A / den**2, 0.0)
        vel_def = np.sqrt(np.sum(deficit**2, axis=1))
        interval_c = _WF_CATEGORIES[i] * (1.0 - vel_def)
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            weibull = np.exp(-((_WF_V1[None, :] / interval_c[:, None]) ** _WF_WEIBULL_K)) - np.exp(-((_WF_V2[None, :] / interval_c[:, None]) ** _WF_WEIBULL_K))
            rated = np.exp(-((_WF_RATED / interval_c) ** _WF_WEIBULL_K)) - np.exp(-((_WF_CUT_OUT / interval_c) ** _WF_WEIBULL_K))
        total[i] = float(np.nansum(_WF_CURVE[None, :] * weibull) + np.nansum(1500.0 * rated))
    return total


def _wind_farm_objective(x: np.ndarray) -> float:
    """Negative expected farm power ``-sum_i fre(i) * sum_j power_ij`` (MATLAB RC44).

    Parameters
    ----------
    x : np.ndarray
        Turbine coordinates in metres, interleaved ``[x1, y1, x2, y2, ...]``.

    Returns
    -------
    float
        The objective value (minimizing it maximizes production).
    """
    return float(-np.dot(_WF_FREQUENCIES, _wind_wake_deficit(x)))


def _wind_farm_separations(x: np.ndarray) -> np.ndarray:
    """Pair-wise minimum-distance violations of the wind farm layout.

    Reproduces the two nested MATLAB loops literally, including their off-by-one
    upper bound ``for j = (i+1):(0.5*D)-1``, which never pairs the last turbine
    with any other one; only 91 of the 105 distances are therefore checked.

    Parameters
    ----------
    x : np.ndarray
        Turbine coordinates in metres, interleaved ``[x1, y1, x2, y2, ...]``.

    Returns
    -------
    np.ndarray
        91 values ``5*R - distance``, feasible when ``<= 0``.
    """
    coords = np.asarray(x, dtype=float)
    xs = coords[0::2]
    ys = coords[1::2]
    n_pairs = _WF_TURBINES
    values = [5.0 * _WF_RADIUS - np.hypot(xs[i] - xs[j], ys[i] - ys[j]) for i in range(n_pairs) for j in range(i + 1, n_pairs - 1)]
    return np.array(values, dtype=float)


@define(name="Wind Farm Layout Problem", bounds=np.array([(40.0, 1960.0)] * 30), n_dims=30, n_cons=91, n_eq_cons=0, n_ineq_cons=91, f_global=F_GLOBAL[44])
class WindFarmLayoutProblem(EngineerProblem):
    """Wind farm layout optimization (RC44).

    Fifteen turbines of rotor radius 40 m are placed inside the square
    ``[40, 1960]^2`` by giving their coordinates directly. Minimizing the
    objective maximizes the expected annual production under a 24-sector Weibull
    wind rose with Jensen wake deficits. The inequalities are the pairwise
    minimum-separation requirements; there are no equalities, so ``constraints``
    returns the raw inequalities.

    Two faithful reproductions of official-code quirks: the double loop that
    builds them runs ``for j = (i+1):(0.5*D)-1``, so turbine 15 is never checked
    against any other one and only 91 of the 105 separations appear; and the
    constants ``H``, ``X``, ``Y`` and ``minDistance`` of the MATLAB block are
    unused and therefore not ported.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the negative expected farm power.

        Parameters
        ----------
        x : np.ndarray
            Turbine coordinates in metres, interleaved ``[x1, y1, ...]``.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([_wind_farm_objective(x)])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return the 91 pairwise separation violations ``5*R - distance``.

        Parameters
        ----------
        x : np.ndarray
            Turbine coordinates in metres, interleaved ``[x1, y1, ...]``.

        Returns
        -------
        np.ndarray
            Inequality values, feasible when ``<= 0``.
        """
        return _wind_farm_separations(x)
