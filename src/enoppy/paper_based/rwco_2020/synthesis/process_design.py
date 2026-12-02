"""RC13 — Process Design Problem (RWCO 2020).

Minimizes the process design cost over five continuous variables subject to
three polynomial inequalities built from the constant table ``A``. Known quirk:
the objective uses ``-0.835689*y1*x3`` where many textbook statements write
``+0.835689*y1*x3``; the MATLAB sign wins because ``f* = 26887`` is only
attainable with it (at ``x1 = 17.85``).

Ported from ``cec20_func.m`` (``prob_k == 13``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(
    name="Process Design Problem",
    bounds=np.array([(27.0, 45.0), (27.0, 45.0), (27.0, 45.0), (77.51, 102.49), (32.51, 45.49)]),
    n_dims=5,
    n_cons=RC_META[13][2],
    n_eq_cons=0,
    n_ineq_cons=3,
    f_global=F_GLOBAL[13],
)
class ProcessDesignProblem(EngineerProblem):
    """Process Design Problem (RC13), five variables, ``y1 = x4`` and ``y2 = x5`` integer.

    Minimizes ``-5.357854*x1**2 - 0.835689*y1*x3 - 37.29329*y1 + 40792.141``
    subject to three polynomial inequalities built from the constant table
    ``a``. Both discrete variables are rounded internally. Unlike the classic
    textbook statement of this problem, the official code applies the ``x1``
    quadratic coefficient to ``x1**2`` (not ``x3**2``), so ``x1`` is pushed to
    its lower bound; the published optimum ``f* = 26887`` lies slightly below
    the Cal_par box at ``x1 = 17.85`` and is approached from inside it.
    """

    A: Final[np.ndarray] = Static[[85.334407, 0.0056858, 0.0006262, 0.0022053, 80.51249, 0.0071317, 0.0029955, 0.0021813, 9.300961, 0.0047026, 0.0012547, 0.0019085]]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variables ``y1`` and ``y2`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose fourth and fifth components are integers.
        """
        x = np.array(x, dtype=float)
        x[3] = matlab_round(x[3])
        x[4] = matlab_round(x[4])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the process design cost after internal rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.amend_position(x)
        x1, x3, y1 = x[0], x[2], x[3]
        f1 = -5.357854 * x1**2 - 0.835689 * y1 * x3 - 37.29329 * y1 + 40792.141
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the three design inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Three inequality values, computed on the internally rounded integers.
        """
        x = self.amend_position(x)
        x1, x2, x3, y1, y2 = x
        a = self.A
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = a[0] + a[1] * y2 * x3 + a[2] * y1 * x2 - a[3] * y1 * y1 * x3 - 92.0
        gx[1] = a[4] + a[5] * y2 * x3 + a[6] * y1 * x2 + a[7] * x1**2 - 90.0 - 20.0
        gx[2] = a[8] + a[9] * y1 * x2 + a[10] * y1 * x1 + a[11] * x1 * x2 - 20.0 - 5.0
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Three inequality values.
        """
        return self.inequalities(x)
