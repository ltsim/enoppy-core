"""RC29 — Gas Transmission Compressor Design (RWCO 2020).

Minimizes the compressor cost function of a gas transmission pipeline over
four variables, subject to one inequality constraint.

Ported from ``cec20_func.m`` (``prob_k == 29``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[29][0], bounds=np.array([(20, 50), (1, 10), (20, 50), (0.1, 60)]), n_dims=4, n_cons=1, n_ineq_cons=1, f_global=F_GLOBAL[29])
class GasTransmissionCompressorDesignProblem(EngineerProblem):
    """Gas transmission compressor design problem. [x1, x2, x3, x4]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = 8.61e5 * x[0] ** 0.5 * x[1] * x[2] ** (-2 / 3) * x[3] ** (-1 / 2) + 3.69e4 * x[2] + 7.72e8 * x[0] ** (-1) * x[1] ** 0.219 - 765.43e6 * x[0] ** (-1)
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        gx = x[3] * x[1] ** (-2) + x[1] ** (-2) - 1
        return np.atleast_1d(np.asarray(gx, dtype=float)).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
