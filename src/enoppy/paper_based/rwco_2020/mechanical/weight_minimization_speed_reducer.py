"""RC15 — Weight Minimization of a Speed Reducer (RWCO 2020).

Minimizes the weight of a speed reducer over seven continuous design
variables subject to eleven bending-stress, shaft-buckling and dimensional
inequalities.

Ported from ``cec20_func.m`` (``prob_k == 15``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(
    name=RC_META[15][0],
    bounds=np.array([(2.6, 3.6), (0.7, 0.8), (17, 28), (7.3, 8.3), (7.3, 8.3), (2.9, 3.9), (5, 5.5)]),
    n_dims=7,
    n_cons=11,
    n_ineq_cons=11,
    f_global=F_GLOBAL[15],
)
class WeightMinimizationSpeedReducerProblem(EngineerProblem):
    """Weight minimization of a speed reducer. [x1, x2, ..., x7]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = (
            0.7854 * x[0] * x[1] ** 2 * (3.3333 * x[2] ** 2 + 14.9334 * x[2] - 43.0934)
            - 1.508 * x[0] * (x[5] ** 2 + x[6] ** 2)
            + 7.477 * (x[5] ** 3 + x[6] ** 3)
            + 0.7854 * (x[3] * x[5] ** 2 + x[4] * x[6] ** 2)
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        gx = np.zeros(11)
        gx[0] = -x[0] * x[1] ** 2 * x[2] + 27
        gx[1] = -x[0] * x[1] ** 2 * x[2] ** 2 + 397.5
        gx[2] = -x[1] * x[5] ** 4 * x[2] * x[3] ** (-3) + 1.93
        gx[3] = -x[1] * x[6] ** 4 * x[2] / x[4] ** 3 + 1.93
        gx[4] = 10 * x[5] ** (-3) * np.sqrt(16.91e6 + (745 * x[3] / (x[1] * x[2])) ** 2) - 1100
        gx[5] = 10 * x[6] ** (-3) * np.sqrt(157.5e6 + (745 * x[4] / (x[1] * x[2])) ** 2) - 850
        gx[6] = x[1] * x[2] - 40
        gx[7] = -x[0] / x[1] + 5
        gx[8] = x[0] / x[1] - 12
        gx[9] = 1.5 * x[5] - x[3] + 1.9
        gx[10] = 1.1 * x[6] - x[4] + 1.9
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
