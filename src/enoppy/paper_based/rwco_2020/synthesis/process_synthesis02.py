"""RC12 — Process Synthesis Problem (case 2) (RWCO 2020).

A small MINLP over seven variables: quadratic deviation objective over three
continuous process variables and four binary structure choices, with nine
quadratic inequalities. The binaries are rounded internally.

Ported from ``cec20_func.m`` (``prob_k == 12``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(
    name="Process Synthesis Problem (case 2)",
    bounds=np.array([(0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (-0.51, 1.49), (-0.51, 1.49), (-0.51, 1.49), (-0.51, 1.49)]),
    n_dims=7,
    n_cons=RC_META[12][2],
    n_eq_cons=0,
    n_ineq_cons=9,
    f_global=F_GLOBAL[12],
)
class ProcessSynthesis02Problem(EngineerProblem):
    """Process Synthesis Problem case 2 (RC12), seven variables, ``y1..y4`` binary.

    A small MINLP: quadratic deviation objective over three continuous process
    variables and four binary structure choices, with nine quadratic
    inequalities. The binaries are rounded internally.
    """

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the four binary variables rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose last four components are integers.
        """
        x = np.array(x, dtype=float)
        x[3:] = matlab_round(x[3:])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the synthesis objective after internal rounding.

        ``(y1-1)**2 + (y2-1)**2 + (y3-1)**2 - log(y4+1) + (x1-1)**22 + (x2-2)**2 + (x3-3)**2``

        The exponent 22 on the first term follows the official code
        (``(x1-1).^22``); most textbook statements of this classic problem use
        the square, which changes the landscape substantially.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.amend_position(x)
        f1 = (x[3] - 1.0) ** 2 + (x[4] - 1.0) ** 2 + (x[5] - 1.0) ** 2 - np.log(x[6] + 1.0) + (x[0] - 1.0) ** 22 + (x[1] - 2.0) ** 2 + (x[2] - 3.0) ** 2
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the nine inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Nine inequality values, computed on the internally rounded binaries.
        """
        x = self.amend_position(x)
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[0] + x[1] + x[2] + x[3] + x[4] + x[5] - 5.0
        gx[1] = x[5] ** 2 + x[0] ** 2 + x[1] ** 2 + x[2] ** 2 - 5.5
        gx[2] = x[0] + x[3] - 1.2
        gx[3] = x[1] + x[4] - 1.8
        gx[4] = x[2] + x[5] - 2.5
        gx[5] = x[0] + x[6] - 1.2
        gx[6] = x[4] ** 2 + x[1] ** 2 - 1.64
        gx[7] = x[5] ** 2 + x[2] ** 2 - 4.25
        gx[8] = x[4] ** 2 + x[2] ** 2 - 4.64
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
            Nine inequality values.
        """
        return self.inequalities(x)
