"""RC20 — Three-Bar Truss Design (RWCO 2020).

Minimizes the total weight of a three-bar truss over the two cross-section
areas subject to three stress inequalities.

Ported from ``cec20_func.m`` (``prob_k == 20``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[20][0], bounds=np.array([(0.0, 1.0), (0.0, 1.0)]), n_dims=2, n_cons=3, n_ineq_cons=3, f_global=F_GLOBAL[20])
class ThreeBarTrussDesignProblem(EngineerProblem):
    """Three-bar truss design problem. [x1, x2]."""

    PP: Final[int] = 2
    XICHMA: Final[int] = 2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = (2 * np.sqrt(2) * x[0] + x[1]) * 100
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        gx = np.zeros(3)
        gx[0] = (np.sqrt(2) * x[0] + x[1]) / (np.sqrt(2) * x[0] ** 2 + 2 * x[0] * x[1]) * self.PP - self.XICHMA
        gx[1] = x[1] / (np.sqrt(2) * x[0] ** 2 + 2 * x[0] * x[1]) * self.PP - self.XICHMA
        gx[2] = 1 / (np.sqrt(2) * x[1] + x[0]) * self.PP - self.XICHMA
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
