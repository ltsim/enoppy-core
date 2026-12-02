"""RC05 — Haverly's Pooling Problem (RWCO 2020).

The classic nonconvex pooling formulation: maximize net product value (written
as a negated minimum) under four material balances and two quality-blending
inequalities, over nine continuous variables.

Ported from ``cec20_func.m`` (``prob_k == 5``) of Kumar et al. (2020),
*A test-suite of non-convex constrained optimization problems from the
real-world and some baseline results*, Swarm and Evolutionary Computation
56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality


@define(
    name="Haverly's Pooling Problem",
    bounds=np.array([(0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 200.0)]),
    n_dims=9,
    n_cons=RC_META[5][2],
    n_eq_cons=4,
    n_ineq_cons=2,
    f_global=F_GLOBAL[5],
)
class HaverlyPoolingProblem(EngineerProblem):
    """Haverly's Pooling Problem (RC05), nine continuous variables.

    The classic nonconvex pooling formulation: maximize net product value
    (written as a negated minimum) under four material balances and two
    quality-blending inequalities.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the negated pool revenue (maximum turns into a minimum).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = -(9.0 * x[0] + 15.0 * x[1] - 6.0 * x[2] - 16.0 * x[3] - 10.0 * (x[4] + x[5]))
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw four material-balance equalities ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Four raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[6] + x[7] - x[2] - x[3]
        hx[1] = x[0] - x[6] - x[4]
        hx[2] = x[1] - x[7] - x[5]
        hx[3] = x[8] * x[6] + x[8] * x[7] - 3.0 * x[2] - x[3]
        return hx

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the two quality-blending inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Two inequality values.
        """
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[8] * x[6] + 2.0 * x[4] - 2.5 * x[0]
        gx[1] = x[8] * x[7] + 2.0 * x[5] - 1.5 * x[1]
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Concatenation of four folded equalities and two inequalities.
        """
        return np.concatenate([equality_as_inequality(self.equalities(x), self.epsilon), self.inequalities(x)])
