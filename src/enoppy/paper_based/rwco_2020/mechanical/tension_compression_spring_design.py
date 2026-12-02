"""RC17 — Tension/Compression Spring Design (case 1) (RWCO 2020).

Minimizes the weight of a tension/compression spring over wire diameter,
coil diameter and coil count subject to four stress and deflection
inequalities.

Ported from ``cec20_func.m`` (``prob_k == 17``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[17][0], bounds=np.array([(0.05, 2.0), (0.25, 1.3), (2.0, 15.0)]), n_dims=3, n_cons=4, n_ineq_cons=4, f_global=F_GLOBAL[17])
class TensionCompressionSpringDesignProblem(EngineerProblem):
    """Tension/compression spring design (case 1). [x1, x2, x3].

    The official evaluator computes four inequalities even though ``Cal_par.m``
    declares three; the code wins.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = x[0] ** 2 * x[1] * (x[2] + 2)
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        gx = np.zeros(4)
        gx[0] = 1 - (x[1] ** 3 * x[2]) / (71785 * x[0] ** 4)
        gx[1] = (4 * x[1] ** 2 - x[0] * x[1]) / (12566 * (x[1] * x[0] ** 3 - x[0] ** 4)) + 1 / (5108 * x[0] ** 2) - 1
        gx[2] = 1 - 140.45 * x[0] / (x[1] ** 2 * x[2])
        gx[3] = (x[0] + x[1]) / 1.5 - 1
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
