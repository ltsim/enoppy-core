"""RC19 — Welded Beam Design (RWCO 2020).

Minimizes the fabrication cost of a welded steel beam over weld thickness,
weld length, bar width and bar thickness subject to five stress, deflection
and buckling inequalities.

Ported from ``cec20_func.m`` (``prob_k == 19``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[19][0], bounds=np.array([(0.125, 2), (0.1, 10), (0.1, 10), (0.1, 2)]), n_dims=4, n_cons=5, n_ineq_cons=5, f_global=F_GLOBAL[19])
class WeldedBeamDesignProblem(EngineerProblem):
    """Welded beam design. [x1, x2, x3, x4]."""

    P: Final[int] = 6000
    L: Final[int] = 14
    DELTA_MAX: Final[float] = 0.25
    E: Final[float] = 30000000.0
    G: Final[float] = 12000000.0
    T_MAX: Final[int] = 13600
    SIGMA_MAX: Final[int] = 30000

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = 1.10471 * x[0] ** 2 * x[1] + 0.04811 * x[2] * x[3] * (14 + x[1])
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        P, L = self.P, self.L
        Pc = 4.013 * self.E * np.sqrt(x[2] ** 2 * x[3] ** 6 / 30) / L**2 * (1 - x[2] / (2 * L) * np.sqrt(self.E / (4 * self.G)))
        sigma = 6 * P * L / (x[3] * x[2] ** 2)
        delta = 6 * P * L**3 / (self.E * x[2] ** 2 * x[3])
        J = 2 * (np.sqrt(2) * x[0] * x[1] * (x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4))
        R = np.sqrt(x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4)
        M = P * (L + x[1] / 2)
        ttt = M * R / J
        tt = P / (np.sqrt(2) * x[0] * x[1])
        t = np.sqrt(tt**2 + 2 * tt * ttt * x[1] / (2 * R) + ttt**2)
        gx = np.zeros(5)
        gx[0] = t - self.T_MAX
        gx[1] = sigma - self.SIGMA_MAX
        gx[2] = x[0] - x[3]
        gx[3] = delta - self.DELTA_MAX
        gx[4] = P - Pc
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
