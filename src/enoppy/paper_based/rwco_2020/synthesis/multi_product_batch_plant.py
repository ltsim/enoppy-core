"""RC14 — Multi-Product Batch Plant (RWCO 2020).

Minimizes tank capital cost ``alpha * sum(Nj * Vj**beta)`` over ten variables,
with ``N1..N3`` integer, subject to a horizon constraint, three per-tank
capacity constraints combining both products, and six batch-time constraints —
ten inequalities total, following the official evaluator. Known quirk: the
capacity constraints are combined per tank (ten inequalities, not the split
thirteen); the published ``f* = 53638.94`` lies on the boundary of a slightly
larger box than Cal_par's, so this port reproduces the official code, not the
paper's reported best-known value.

Ported from ``cec20_func.m`` (``prob_k == 14``) of Kumar et al. (2020), Swarm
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
    name="Multi-Product Batch Plant",
    bounds=np.array([(0.51, 3.49), (0.51, 3.49), (0.51, 3.49), (250.0, 2500.0), (250.0, 2500.0), (250.0, 2500.0), (6.0, 20.0), (4.0, 16.0), (40.0, 700.0), (10.0, 450.0)]),
    n_dims=10,
    n_cons=RC_META[14][2],
    n_eq_cons=0,
    n_ineq_cons=10,
    f_global=F_GLOBAL[14],
)
class MultiProductBatchPlantProblem(EngineerProblem):
    """Multi-Product Batch Plant (RC14), ten variables, ``N1..N3`` integer.

    Minimizes tank capital cost ``alpha * sum(Nj * Vj**beta)`` subject to the
    horizon constraint, three per-tank capacity constraints combining both
    products (``S[0,j]*B1 + S[1,j]*B2 - Vj <= 0``), and six batch-time
    constraints; ten inequalities total, following the official evaluator.
    The published optimum ``f* = 53638.94`` lies on the boundary of a slightly
    larger box than Cal_par's (e.g. ``Nj = 1`` at ``V1 = 502``); inside the
    official bounds the constrained optimum sits on the ``V1`` lower bound at
    roughly ``6.6e4``, so this port reproduces the official code, not the paper's
    reported best-known value.
    """

    S: Final[np.ndarray] = Static[[[2.0, 3.0, 4.0], [4.0, 6.0, 3.0]]]
    T: Final[np.ndarray] = Static[[[8.0, 20.0, 8.0], [16.0, 4.0, 4.0]]]
    H: Final[float] = 6000.0
    ALP: Final[float] = 250.0
    BETA: Final[float] = 0.6
    Q1: Final[float] = 40000.0
    Q2: Final[float] = 20000.0

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer tank counts ``N1..N3`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose first three components are integers.
        """
        x = np.array(x, dtype=float)
        x[:3] = matlab_round(x[:3])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the tank capital cost after internal rounding of ``N1..N3``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.amend_position(x)
        N1, N2, N3, V1, V2, V3 = x[:6]
        f1 = self.ALP * (N1 * V1**self.BETA + N2 * V2**self.BETA + N3 * V3**self.BETA)
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the ten inequalities in the ``g(x) <= 0`` convention.

        Mirrors the official ``prob_k == 14`` block: one production-horizon
        constraint, three per-tank capacities combining both products, and six
        minimum-batch-time constraints.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Ten inequality values, computed on the internally rounded counts.
        """
        x = self.amend_position(x)
        N1, N2, N3, V1, V2, V3, TL1, TL2, B1, B2 = x
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = self.Q1 * TL1 / B1 + self.Q2 * TL2 / B2 - self.H
        gx[1] = self.S[0, 0] * B1 + self.S[1, 0] * B2 - V1
        gx[2] = self.S[0, 1] * B1 + self.S[1, 1] * B2 - V2
        gx[3] = self.S[0, 2] * B1 + self.S[1, 2] * B2 - V3
        gx[4] = self.T[0, 0] - N1 * TL1
        gx[5] = self.T[0, 1] - N2 * TL1
        gx[6] = self.T[0, 2] - N3 * TL1
        gx[7] = self.T[1, 0] - N1 * TL2
        gx[8] = self.T[1, 1] - N2 * TL2
        gx[9] = self.T[1, 2] - N3 * TL2
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Ten inequality values.
        """
        return self.inequalities(x)
