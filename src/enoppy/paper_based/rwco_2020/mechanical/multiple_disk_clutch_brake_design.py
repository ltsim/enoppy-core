"""RC21 — Multiple Disk Clutch Brake Design (RWCO 2020).

Minimizes the mass of a multiple-disk clutch brake over actuation force,
friction disk radii, disk count and thickness subject to eight torque,
pressure and dimensional inequalities.

Ported from ``cec20_func.m`` (``prob_k == 21``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[21][0], bounds=np.array([(60, 80.99), (90, 110.99), (1, 3.99), (0, 1000.99), (2, 9.99)]), n_dims=5, n_cons=8, n_ineq_cons=8, f_global=F_GLOBAL[21])
class MultipleDiskClutchBrakeDesignProblem(EngineerProblem):
    """Multiple disk clutch brake design problem. [x1, x2, x3, x4, x5].

    The official evaluator computes eight inequalities even though
    ``Cal_par.m`` declares seven; the code wins.
    """

    MF: Final[int] = 3
    MS: Final[int] = 40
    IZ: Final[int] = 55
    N: Final[int] = 250
    TMAX: Final[int] = 15
    S: Final[float] = 1.5
    DELTA: Final[float] = 0.5
    VSRMAX: Final[int] = 10
    RHO: Final[float] = 7.8e-06
    PMAX: Final[int] = 1
    MU: Final[float] = 0.6
    LMAX: Final[int] = 30
    DELR: Final[int] = 20

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = np.pi * (x[1] ** 2 - x[0] ** 2) * x[2] * (x[4] + 1) * self.RHO
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        Rsr = 2 / 3 * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 * x[0] ** 2)
        Vsr = np.pi * Rsr * self.N / 30
        A = np.pi * (x[1] ** 2 - x[0] ** 2)
        Prz = x[3] / A
        w = np.pi * self.N / 30
        Mh = 2 / 3 * self.MU * x[3] * x[4] * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 - x[0] ** 2)
        T = self.IZ * w / (Mh + self.MF)
        gx = np.zeros(8)
        gx[0] = -x[1] + x[0] + self.DELR
        gx[1] = (x[4] + 1) * (x[2] + self.DELTA) - self.LMAX
        gx[2] = Prz - self.PMAX
        gx[3] = Prz * Vsr - self.PMAX * self.VSRMAX
        gx[4] = Vsr - self.VSRMAX
        gx[5] = T - self.TMAX
        gx[6] = self.S * self.MS - Mh
        gx[7] = -T
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
