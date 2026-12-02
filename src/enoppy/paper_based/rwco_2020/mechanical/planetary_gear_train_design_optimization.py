"""RC22 — Planetary Gear Train Design Optimization (RWCO 2020).

Minimizes the worst gear-ratio error of a planetary gear train over tooth
counts, a planet-count index and two module indices subject to one
assembly equality and ten geometric inequalities.

Ported from ``cec20_func.m`` (``prob_k == 22``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, equality_as_inequality


@define(
    name=RC_META[22][0],
    bounds=np.array([(16.51, 96.49), (13.51, 54.49), (13.51, 51.49), (16.51, 46.49), (13.51, 51.49), (47.51, 124.49), (0.51, 3.49), (0.51, 6.49), (0.51, 6.49)]),
    n_dims=9,
    n_cons=11,
    n_eq_cons=1,
    n_ineq_cons=10,
    f_global=F_GLOBAL[22],
)
class PlanetaryGearTrainDesignOptimizationProblem(EngineerProblem):
    """Planetary gear train design optimization problem. [x1, x2, ..., x9].

    All nine variables are rounded (``x = round(abs(x))`` in MATLAB); the last
    two index the number of planets ``Pind = [3, 4, 5]`` and the modules
    ``mind = [1.75, 2, 2.25, 2.5, 2.75, 3.0]`` with MATLAB 1-based indexing.
    """

    PIND: Final[np.ndarray] = Static[np.array([3, 4, 5], dtype=float)]
    MIND: Final[np.ndarray] = Static[[1.75, 2.0, 2.25, 2.5, 2.75, 3.0]]
    DMAX: Final[int] = 220
    DLT22: Final[float] = 0.5
    DLT33: Final[float] = 0.5
    DLT55: Final[float] = 0.5
    DLT35: Final[float] = 0.5
    DLT34: Final[float] = 0.5
    DLT56: Final[float] = 0.5

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round every variable to an integer, mirroring ``round(abs(x))``."""
        x = np.abs(as_float(x))
        x = np.round(x)
        x[6] = min(max(x[6], 1), 3)
        x[7] = min(max(x[7], 1), 6)
        x[8] = min(max(x[8], 1), 6)
        return x

    def _teeth_and_moduli(self, x: np.ndarray) -> tuple[float, ...]:
        """Split an amended solution into tooth counts, planet count and modules."""
        N1, N2, N3, N4, N5, N6 = x[:6]
        p = self.PIND[int(x[6]) - 1]
        m1 = self.MIND[int(x[7]) - 1]
        m2 = self.MIND[int(x[8]) - 1]
        return N1, N2, N3, N4, N5, N6, p, m1, m2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        N1, N2, N3, N4, _N5, N6, _, _, _ = self._teeth_and_moduli(self.amend_position(x))
        i1 = N6 / N4
        i01 = 3.11
        i2 = N6 * (N1 * N3 + N2 * N4) / (N1 * N3 * (N6 - N4))
        i02 = 1.84
        iR = -(N2 * N6 / (N1 * N3))
        i0R = -3.11
        f1 = max(i1 - i01, i2 - i02, iR - i0R)
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the raw equality constraint values h(x)."""
        _N1, _N2, _N3, N4, _N5, N6, p, _, _ = self._teeth_and_moduli(self.amend_position(x))
        hx = np.remainder(N6 - N4, p)
        return np.atleast_1d(np.asarray(hx, dtype=float)).ravel()

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        N1, N2, N3, N4, N5, N6, p, m1, m2 = self._teeth_and_moduli(self.amend_position(x))
        gx = np.zeros(10)
        gx[0] = m2 * (N6 + 2.5) - self.DMAX
        gx[1] = m1 * (N1 + N2) + m1 * (N2 + 2) - self.DMAX
        gx[2] = m2 * (N4 + N5) + m2 * (N5 + 2) - self.DMAX
        gx[3] = np.abs(m1 * (N1 + N2) - m2 * (N6 - N3)) - m1 - m2
        gx[4] = -((N1 + N2) * np.sin(np.pi / p) - N2 - 2 - self.DLT22)
        gx[5] = -((N6 - N3) * np.sin(np.pi / p) - N3 - 2 - self.DLT33)
        gx[6] = -((N4 + N5) * np.sin(np.pi / p) - N5 - 2 - self.DLT55)
        arg = ((N6 - N3) ** 2 + (N4 + N5) ** 2 - (N3 + N5) ** 2) / (2 * (N6 - N3) * (N4 + N5))
        if np.abs(arg) > 1 or not np.isfinite(arg):
            gx[7] = 1e6
        else:
            beta = np.arccos(arg)
            gx[7] = (N3 + N5 + 2 + self.DLT35) ** 2 - ((N6 - N3) ** 2 + (N4 + N5) ** 2 - 2 * (N6 - N3) * (N4 + N5) * np.cos(2 * np.pi / p - beta))
        gx[8] = -(N6 - 2 * N3 - N4 - 4 - 2 * self.DLT34)
        gx[9] = -(N6 - N4 - 2 * N5 - 4 - 2 * self.DLT56)
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        x = self.amend_position(x)
        hx_values = equality_as_inequality(self.equalities(x), self.epsilon)
        gx_values = self.inequalities(x)
        return np.concatenate((hx_values.ravel(), gx_values.ravel()))
