"""RC04 — Reactor Network Design (RWCO 2020).

Maximizes the exit concentration ``x4`` (as ``f = -x4``) of a two-CSTR
series-parallel network subject to four mass-balance equalities and one
total-volume inequality, over six continuous variables.

Ported from ``cec20_func.m`` (``prob_k == 4``) of Kumar et al. (2020),
*A test-suite of non-convex constrained optimization problems from the
real-world and some baseline results*, Swarm and Evolutionary Computation
56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality


@define(
    name="Reactor Network Design",
    bounds=((0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (1e-05, 16.0), (1e-05, 16.0)),
    n_dims=6,
    n_cons=RC_META[4][2],
    n_eq_cons=4,
    n_ineq_cons=1,
    f_global=F_GLOBAL[4],
)
class ReactorNetworkDesignProblem(EngineerProblem):
    """Reactor Network Design (RC04), six continuous variables.

    Maximizes the exit concentration ``x4`` (as ``f = -x4``) of a two-CSTR
    series-parallel network subject to four mass-balance equalities and one
    total-volume inequality.
    """

    #: First-order rate constants of the two-CSTR network.
    K1: Final[float] = 0.09755988
    K2: Final[float] = 0.99 * 0.09755988
    K3: Final[float] = 0.0391908
    K4: Final[float] = 0.9 * 0.0391908

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the negated outlet concentration ``-x4``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([-x[3]])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw four steady-state mass-balance equalities ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Four raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + self.K1 * x[1] * x[4] - 1.0
        hx[1] = x[1] - x[0] + self.K2 * x[1] * x[5]
        hx[2] = x[2] + x[0] + self.K3 * x[2] * x[4] - 1.0
        hx[3] = x[3] - x[2] + x[1] - x[0] + self.K4 * x[3] * x[5]
        return hx

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the reactor-volume inequality ``sqrt(x5) + sqrt(x6) - 4``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Single inequality value, feasible when ``<= 0``.
        """
        return np.array([np.sqrt(x[4]) + np.sqrt(x[5]) - 4.0])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Concatenation of four folded equalities and one inequality.
        """
        return np.concatenate([equality_as_inequality(self.equalities(x), self.epsilon), self.inequalities(x)])
