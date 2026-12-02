"""RC01 — Heat Exchanger Network Design (case 1) (RWCO 2020).

Minimizes ``35*x1**0.6 + 35*x2**0.6`` for a nine-variable network subject to
eight equalities that link exchanger areas and duties through energy balances
and log-mean temperature differences.

Ported from ``cec20_func.m`` (``prob_k == 1``) of Kumar et al. (2020),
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
    name="Heat Exchanger Network Design (case 1)",
    bounds=np.array([(0.0, 10.0), (0.0, 200.0), (0.0, 100.0), (0.0, 200.0), (1000.0, 2000000.0), (0.0, 600.0), (100.0, 600.0), (100.0, 600.0), (100.0, 900.0)]),
    n_dims=9,
    n_cons=RC_META[1][2],
    n_eq_cons=8,
    n_ineq_cons=0,
    f_global=F_GLOBAL[1],
)
class HeatExchangerNetworkDesignCase1Problem(EngineerProblem):
    """Heat Exchanger Network Design case 1 (RC01), nine continuous variables.

    Minimizes ``35*x1**0.6 + 35*x2**0.6`` subject to eight equalities that link
    exchanger areas and duties through energy balances and log-mean
    temperature differences.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the exchanger-area cost ``35*x1**0.6 + 35*x2**0.6``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([35.0 * x[0] ** 0.6 + 35.0 * x[1] ** 0.6])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw eight equality constraints ``h(x)`` of the network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Eight raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = 200.0 * x[0] * x[3] - x[2]
        hx[1] = 200.0 * x[1] * x[5] - x[4]
        hx[2] = x[2] - 10000.0 * (x[6] - 100.0)
        hx[3] = x[4] - 10000.0 * (300.0 - x[6])
        hx[4] = x[2] - 10000.0 * (600.0 - x[7])
        hx[5] = x[4] - 10000.0 * (900.0 - x[8])
        hx[6] = x[3] * np.log(abs(x[7] - 100.0) + 1e-8) - x[3] * np.log((600.0 - x[6]) + 1e-8) - x[7] + x[6] + 500.0
        hx[7] = x[5] * np.log(abs(x[8] - x[6]) + 1e-8) - x[5] * np.log(600.0) - x[8] + x[6] + 600.0
        return hx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Eight folded constraint values.
        """
        return equality_as_inequality(self.equalities(x), self.epsilon)
