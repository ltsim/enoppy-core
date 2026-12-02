"""RC10 — Process Flow Sheeting Problem (RWCO 2020).

Minimizes ``-0.7*x3 + 5*(x1 - 0.5)**2 + 0.8`` under three inequalities over
three variables, with ``x3`` treated as an integer. The official Cal_par orders
the variables as ``[x1, x2, x3]`` with ``x2`` in the negative interval.

Ported from ``cec20_func.m`` (``prob_k == 10``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(
    name="Process Flow Sheeting Problem",
    bounds=np.array([(0.2, 1.0), (-2.22554, -1.0), (-0.51, 1.49)]),
    n_dims=3,
    n_cons=RC_META[10][2],
    n_eq_cons=0,
    n_ineq_cons=3,
    f_global=F_GLOBAL[10],
)
class ProcessFlowSheetingProblem(EngineerProblem):
    """Process Flow Sheeting Problem (RC10), three variables, ``x3`` integer.

    Minimizes ``-0.7*x3 + 5*(x1 - 0.5)**2 + 0.8`` under three inequalities;
    ``x3`` is rounded internally by the official evaluator. Note the official
    Cal_par orders the variables as ``[x1, x2, x3]`` with ``x2`` in the negative
    interval.
    """

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variable ``x3`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose third component is an integer.
        """
        x = np.array(x, dtype=float)
        x[2] = matlab_round(x[2])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the sheeting cost ``-0.7*x3 + 5*(x1 - 0.5)**2 + 0.8`` after rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.amend_position(x)
        return np.array([-0.7 * x[2] + 5.0 * (x[0] - 0.5) ** 2 + 0.8])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the three inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Three inequality values, computed on the internally rounded ``x3``.
        """
        x = self.amend_position(x)
        g1 = -np.exp(x[0] - 0.2) - x[1]
        g2 = x[1] + 1.1 * x[2] + 1.0
        g3 = x[0] - x[2] - 0.2
        return np.array([g1, g2, g3])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Three inequality values.
        """
        return self.inequalities(x)
