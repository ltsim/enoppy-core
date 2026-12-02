"""RC08 — Process Synthesis Problem (case 1) (RWCO 2020).

Minimizes ``2*x1 + round(x2)`` under two quadratic/linear inequalities over two
variables, with ``x2`` treated as an integer. Known quirk: the evaluator rounds
``x2 = round(x(:,2))`` while ``Cal_par.m`` gives ``x2`` in ``[-0.51, 1.49]``, so
rounding maps much of the box to ``x2 = 0`` or ``1``; the published optimum
``f* = 2.0`` is reachable only at ``(x1, x2) = (0.5, 1)`` after rounding.

Ported from ``cec20_func.m`` (``prob_k == 8``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(name="Process Synthesis Problem (case 1)", bounds=np.array([(0.0, 1.6), (-0.51, 1.49)]), n_dims=2, n_cons=RC_META[8][2], n_eq_cons=0, n_ineq_cons=2, f_global=F_GLOBAL[8])
class ProcessSynthesis01Problem(EngineerProblem):
    """Process Synthesis Problem case 1 (RC08), two variables, ``x2`` integer.

    Minimizes ``2*x1 + round(x2)`` under two quadratic/linear inequalities; the
    official evaluator rounds ``x2`` before everything else.
    """

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variable ``x2`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.
        lb : np.ndarray, optional
            Lower bounds (unused; kept for the base-class signature).
        ub : np.ndarray, optional
            Upper bounds (unused; kept for the base-class signature).

        Returns
        -------
        np.ndarray
            Amended copy whose second component is an integer.
        """
        x = np.array(x, dtype=float)
        x[1] = matlab_round(x[1])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the synthesis cost ``2*x1 + x2`` after internal rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.amend_position(x)
        return np.array([2.0 * x[0] + x[1]])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the two inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Two inequality values, computed on the internally rounded ``x2``.
        """
        x = self.amend_position(x)
        g1 = 1.25 - x[0] ** 2 - x[1]
        g2 = x[0] + x[1] - 1.6
        return np.array([g1, g2])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Two inequality values.
        """
        return self.inequalities(x)
