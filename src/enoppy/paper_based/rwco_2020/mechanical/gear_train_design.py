"""RC31 — Gear Train Design Problem (RWCO 2020).

Minimizes the squared gear-ratio error over four tooth counts. The official
evaluator returns one placeholder inequality and one placeholder equality
(always 0, always feasible).

Ported from ``cec20_func.m`` (``prob_k == 31``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, equality_as_inequality


@define(name=RC_META[31][0], bounds=np.array([(12.0, 60.0)] * 4), n_dims=4, n_cons=2, n_eq_cons=1, n_ineq_cons=1, f_global=F_GLOBAL[31])
class GearTrainDesignProblem(EngineerProblem):
    """Gear train design problem. [x1, x2, x3, x4].

    The official evaluator computes ``g = zeros(ps,1)`` and ``h = zeros(ps,1)``,
    i.e. one trivial placeholder inequality and equality each (always 0, always
    feasible), matching the declared counts of ``Cal_par.m``.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        f1 = (1 / 6.931 - (x[0] * x[1]) / (x[2] * x[3])) ** 2
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (placeholder zero, as in MATLAB)."""
        return np.zeros(1)

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint values (placeholder zero, as in MATLAB)."""
        return np.zeros(1)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        hx_values = equality_as_inequality(self.equalities(x).ravel(), self.epsilon)
        gx_values = self.inequalities(x).ravel()
        return np.concatenate((hx_values, gx_values))
