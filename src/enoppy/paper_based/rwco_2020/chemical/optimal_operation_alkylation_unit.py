"""RC03 — Optimal Operation of Alkylation Unit (RWCO 2020).

Maximizing profit equals minimizing the negative-profit objective; fourteen
nonlinear inequalities model reaction yield, octane, and recycle balances for
a seven-variable unit.

Ported from ``cec20_func.m`` (``prob_k == 3``) of Kumar et al. (2020),
*A test-suite of non-convex constrained optimization problems from the
real-world and some baseline results*, Swarm and Evolutionary Computation
56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META


@define(
    name="Optimal Operation of Alkylation Unit",
    bounds=np.array([(1000.0, 2000.0), (0.0, 100.0), (2000.0, 4000.0), (0.0, 100.0), (0.0, 100.0), (0.0, 20.0), (0.0, 200.0)]),
    n_dims=7,
    n_cons=RC_META[3][2],
    n_eq_cons=0,
    n_ineq_cons=14,
    f_global=F_GLOBAL[3],
)
class OptimalOperationAlkylationUnitProblem(EngineerProblem):
    """Optimal Operation of an Alkylation Unit (RC03), seven continuous variables.

    Maximizing profit equals minimizing the negative-profit objective; fourteen
    nonlinear inequalities model reaction yield, octane, and recycle balances.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the negated operating profit of the alkylation unit.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = -1.715 * x[0] - 0.035 * x[0] * x[5] - 4.0565 * x[2] - 10.0 * x[1] + 0.063 * x[2] * x[4]
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the fourteen process inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Fourteen inequality values.
        """
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 0.0059553571 * x[5] ** 2 * x[0] + 0.88392857 * x[2] - 0.1175625 * x[5] * x[0] - x[0]
        gx[1] = 1.1088 * x[0] + 0.1303533 * x[0] * x[5] - 0.0066033 * x[0] * x[5] ** 2 - x[2]
        gx[2] = 6.66173269 * x[5] ** 2 + 172.39878 * x[4] - 56.596669 * x[3] - 191.20592 * x[5] - 10000.0
        gx[3] = 1.08702 * x[5] + 0.32175 * x[3] - 0.03762 * x[5] ** 2 - x[4] + 56.85075
        gx[4] = 0.006198 * x[6] * x[3] * x[2] + 2462.3121 * x[1] - 25.125634 * x[1] * x[3] - x[2] * x[3]
        gx[5] = 161.18996 * x[2] * x[3] + 5000.0 * x[1] * x[3] - 489510.0 * x[1] - x[2] * x[3] * x[6]
        gx[6] = 0.33 * x[6] - x[4] + 44.333333
        gx[7] = 0.022556 * x[4] - 0.007595 * x[6] - 1.0
        gx[8] = 0.00061 * x[2] - 0.0005 * x[0] - 1.0
        gx[9] = 0.819672 * x[0] - x[2] + 0.819672
        gx[10] = 24500.0 * x[1] - 250.0 * x[1] * x[3] - x[2] * x[3]
        gx[11] = 1020.4082 * x[3] * x[1] + 1.2244898 * x[2] * x[3] - 100000.0 * x[1]
        gx[12] = 6.25 * x[0] * x[5] + 6.25 * x[0] - 7.625 * x[2] - 100000.0
        gx[13] = 1.22 * x[2] - x[5] * x[0] - x[0] + 1.0
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Fourteen inequality values.
        """
        return self.inequalities(x)
