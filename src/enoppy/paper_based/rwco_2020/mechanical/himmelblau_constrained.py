"""RC32 — Himmelblau's Function (constrained) (RWCO 2020).

Minimizes the Himmelblau-type polynomial over five bounded variables
subject to six inequality constraints built from three auxiliary G-functions.

Ported from ``cec20_func.m`` (``prob_k == 32``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[32][0], bounds=np.array([(78, 102), (33, 45), (27, 45), (27, 45), (27, 45)]), n_dims=5, n_cons=6, n_ineq_cons=6, f_global=F_GLOBAL[32])
class HimmelblauConstrainedProblem(EngineerProblem):
    """Himmelblau's constrained function. [x1, x2, x3, x4, x5]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = 5.3578547 * x[2] ** 2 + 0.8356891 * x[0] * x[4] + 37.293239 * x[0] - 40792.141
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        G1 = 85.334407 + 0.0056858 * x[1] * x[4] + 0.0006262 * x[0] * x[3] - 0.0022053 * x[2] * x[4]
        G2 = 80.51249 + 0.0071317 * x[1] * x[4] + 0.0029955 * x[0] * x[1] + 0.0021813 * x[2] ** 2
        G3 = 9.300961 + 0.0047026 * x[2] * x[4] + 0.0012547 * x[0] * x[2] + 0.0019085 * x[2] * x[3]
        gx = np.zeros(6)
        gx[0] = G1 - 92
        gx[1] = -G1
        gx[2] = G2 - 110
        gx[3] = -G2 + 90
        gx[4] = G3 - 25
        gx[5] = -G3 + 20
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
