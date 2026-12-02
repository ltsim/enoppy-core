"""RC16 — Optimal Design of Industrial Refrigeration System (RWCO 2020).

Minimizes the total cost of a two-stage industrial refrigeration system over
fourteen continuous variables subject to fifteen nonlinear inequalities.

Ported from ``cec20_func.m`` (``prob_k == 16``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[16][0], bounds=np.array([(0.001, 5.0)] * 14), n_dims=14, n_cons=15, n_ineq_cons=15, f_global=F_GLOBAL[16])
class OptimalDesignIndustrialRefrigerationSystemProblem(EngineerProblem):
    """Optimal design of an industrial refrigeration system. [x1, x2, ..., x14]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = (
            63098.88 * x[1] * x[3] * x[11]
            + 5441.5 * x[1] ** 2 * x[11]
            + 115055.5 * x[1] ** 1.664 * x[5]
            + 6172.27 * x[1] ** 2 * x[5]
            + 63098.88 * x[0] * x[2] * x[10]
            + 5441.5 * x[0] ** 2 * x[10]
            + 115055.5 * x[0] ** 1.664 * x[4]
            + 6172.27 * x[0] ** 2 * x[4]
            + 140.53 * x[0] * x[10]
            + 281.29 * x[2] * x[10]
            + 70.26 * x[0] ** 2
            + 281.29 * x[0] * x[2]
            + 281.29 * x[2] ** 2
            + 14437 * x[7] ** 1.8812 * x[11] ** 0.3424 * x[9] * x[13] ** (-1) * x[0] ** 2 * x[6] * x[8] ** (-1)
            + 20470.2 * x[6] ** 2.893 * x[10] ** 0.316 * x[0] ** 2
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        gx = np.zeros(15)
        gx[0] = 1.524 * x[6] ** (-1) - 1
        gx[1] = 1.524 * x[7] ** (-1) - 1
        gx[2] = 0.07789 * x[0] - 2 * x[6] ** (-1) * x[8] - 1
        gx[3] = 7.05305 * x[8] ** (-1) * x[0] ** 2 * x[9] * x[7] ** (-1) * x[1] ** (-1) * x[13] ** (-1) - 1
        gx[4] = 0.0833 / x[12] * x[13] - 1
        gx[5] = 0.04771 * x[9] * x[7] ** 1.8812 * x[11] ** 0.3424 - 1
        gx[6] = 0.0488 * x[8] * x[6] ** 1.893 * x[10] ** 0.316 - 1
        gx[7] = 0.0099 * x[0] / x[2] - 1
        gx[8] = 0.0193 * x[1] / x[3] - 1
        gx[9] = 0.0298 * x[0] / x[4] - 1
        gx[10] = 47.136 * x[1] ** 0.333 / x[9] * x[11] - 1.333 * x[7] * x[12] ** 2.1195 + 62.08 * x[12] ** 2.1195 * x[7] ** 0.2 / (x[11] * x[9]) - 1
        gx[11] = 0.056 * x[1] / x[5] - 1
        gx[12] = 2 / x[8] - 1
        gx[13] = 2 / x[9] - 1
        gx[14] = x[11] / x[10] - 1
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
