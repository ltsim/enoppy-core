"""RC27 — 10-Bar Truss Design (RWCO 2020).

Minimizes the truss weight over ten cross-section areas subject to three
natural-frequency ratio constraints, using the MATLAB truss routines.

Ported from ``cec20_func.m`` (``prob_k == 27``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float
from enoppy.paper_based.rwco_2020._matlab_helpers import cons_bar10, truss_weight


@define(name=RC_META[27][0], bounds=np.array([(6.45e-05, 0.005)] * 10), n_dims=10, n_cons=3, n_ineq_cons=3, f_global=F_GLOBAL[27])
class TenBarTrussDesignProblem(EngineerProblem):
    """10-bar truss design problem. [A1, A2, ..., A10] cross-section areas.

    Objective is the truss weight (:func:`truss_weight`); constraints are the
    three natural-frequency ratios (:func:`cons_bar10`).
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        return np.array([truss_weight(x)])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        return np.atleast_1d(cons_bar10(x)).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
