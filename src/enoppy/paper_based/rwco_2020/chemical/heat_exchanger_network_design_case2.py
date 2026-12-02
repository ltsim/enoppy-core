"""RC02 — Heat Exchanger Network Design (case 2) (RWCO 2020).

Minimizes the sum of three area-cost terms for an eleven-variable network
subject to six duty-balance and three log-mean-temperature-difference
equalities.

Ported from ``cec20_func.m`` (``prob_k == 2``) of Kumar et al. (2020),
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
    name="Heat Exchanger Network Design (case 2)",
    bounds=np.array(
        [
            (10**4, 0.819 * 10**6),
            (10**4, 1.131 * 10**6),
            (10**4, 2.05 * 10**6),
            (0.0, 0.05074),
            (0.0, 0.05074),
            (0.0, 0.05074),
            (100.0, 200.0),
            (100.0, 300.0),
            (100.0, 300.0),
            (100.0, 300.0),
            (100.0, 400.0),
        ]
    ),
    n_dims=11,
    n_cons=RC_META[2][2],
    n_eq_cons=9,
    n_ineq_cons=0,
    f_global=F_GLOBAL[2],
)
class HeatExchangerNetworkDesignCase2Problem(EngineerProblem):
    """Heat Exchanger Network Design case 2 (RC02), eleven continuous variables.

    Minimizes the sum of three area-cost terms subject to six duty-balance and
    three log-mean-temperature-difference equalities.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the three-term area cost of the exchanger network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([(x[0] / (120.0 * x[3])) ** 0.6 + (x[1] / (80.0 * x[4])) ** 0.6 + (x[2] / (40.0 * x[5])) ** 0.6])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw nine equality constraints ``h(x)`` of the network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Nine raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] - 1e4 * (x[6] - 100.0)
        hx[1] = x[1] - 1e4 * (x[7] - x[6])
        hx[2] = x[2] - 1e4 * (500.0 - x[7])
        hx[3] = x[0] - 1e4 * (300.0 - x[8])
        hx[4] = x[1] - 1e4 * (400.0 - x[9])
        hx[5] = x[2] - 1e4 * (600.0 - x[10])
        hx[6] = x[3] * np.log(abs(x[8] - 100.0) + 1e-8) - x[3] * np.log(300.0 - x[6] + 1e-8) - x[8] - x[6] + 400.0
        hx[7] = x[4] * np.log(abs(x[9] - x[6]) + 1e-8) - x[4] * np.log(abs(400.0 - x[7]) + 1e-8) - x[9] + x[6] - x[7] + 400.0
        hx[8] = x[5] * np.log(abs(x[10] - x[7]) + 1e-8) - x[5] * np.log(100.0) - x[10] + x[7] + 100.0
        return hx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Nine folded constraint values.
        """
        return equality_as_inequality(self.equalities(x), self.epsilon)
