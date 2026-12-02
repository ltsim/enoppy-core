"""RC09 — Process Synthesis and Design Problem (RWCO 2020).

Minimizes ``-x3 + 2*x1 + x2`` with one exponential equality and one linear
inequality over three variables, with ``x3`` treated as an integer.

Ported from ``cec20_func.m`` (``prob_k == 9``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(
    name="Process Synthesis and Design Problem",
    bounds=np.array([(0.5, 1.4), (0.5, 1.4), (-0.51, 1.49)]),
    n_dims=3,
    n_cons=RC_META[9][2],
    n_eq_cons=1,
    n_ineq_cons=1,
    f_global=F_GLOBAL[9],
)
class ProcessSynthesisAndDesignProblem(EngineerProblem):
    """Process Synthesis and Design Problem (RC09), three variables, ``x3`` integer.

    Minimizes ``-x3 + 2*x1 + x2`` with one exponential equality and one linear
    inequality; ``x3`` is rounded internally by the official evaluator.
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
        """Return the design cost ``-x3 + 2*x1 + x2`` after internal rounding.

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
        return np.array([-x[2] + 2.0 * x[0] + x[1]])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw equality ``x1 - 2*exp(-x2)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single raw equality value (feasible when ``|h| <= epsilon``).
        """
        return np.array([x[0] - 2.0 * np.exp(-x[1])])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the inequality ``-x1 + x2 + x3`` on the internally rounded ``x``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single inequality value, feasible when ``<= 0``.
        """
        x = self.amend_position(x)
        return np.array([-x[0] + x[1] + x[2]])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, the equality folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Concatenation of one folded equality and one inequality.
        """
        return np.concatenate([equality_as_inequality(self.equalities(x), self.epsilon), self.inequalities(x)])
