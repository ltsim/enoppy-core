"""RC06 — Blending-Pooling-Separation Problem (RWCO 2020).

Minimizes blend cost ``0.9979 + 0.00432*x5 + 0.01517*x13`` subject to
thirty-two equalities covering feed splits, component balances, and
fraction-sum closure (several forced-zero composition variables), over
thirty-eight continuous variables.

Ported from ``cec20_func.m`` (``prob_k == 6``) of Kumar et al. (2020),
*A test-suite of non-convex constrained optimization problems from the
real-world and some baseline results*, Swarm and Evolutionary Computation
56:100693. Bounds from ``Cal_par.m``.

Note: the official evaluator numbers RC06 as the Blending-Pooling-Separation
problem (D = 38) and RC07 as the Propane, Isobutane, n-Butane Nonsharp
Separation (D = 48); this module follows the official numbering, which is the
reverse of the legacy enoppy file order.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality


@define(
    name="Blending-Pooling-Separation Problem",
    bounds=lambda cls: [(0.0, float(hi)) for hi in cls.UB],
    n_dims=38,
    n_cons=RC_META[6][2],
    n_eq_cons=32,
    n_ineq_cons=0,
    f_global=F_GLOBAL[6],
)
class BlendingPoolingSeparationProblem(EngineerProblem):
    """Blending-Pooling-Separation problem (RC06), thirty-eight continuous variables.

    Minimizes blend cost ``0.9979 + 0.00432*x5 + 0.01517*x13`` subject to
    thirty-two equalities covering feed splits, component balances, and
    fraction-sum closure (several forced-zero composition variables).
    """

    #: Cal_par upper bounds; the lower bound is zero for every variable.
    UB: Final[tuple[float, ...]] = (
        90,
        150,
        90,
        150,
        90,
        90,
        150,
        90,
        90,
        90,
        150,
        150,
        90,
        90,
        150,
        90,
        150,
        90,
        150,
        90,
        1,
        1.2,
        1,
        1,
        1,
        0.5,
        1,
        1,
        0.5,
        0.5,
        0.5,
        1.2,
        0.5,
        1.2,
        1.2,
        0.5,
        1.2,
        1.2,
    )

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the blend cost ``0.9979 + 0.00432*x5 + 0.01517*x13``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([0.9979 + 0.00432 * x[4] + 0.01517 * x[12]])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw thirty-two balance and closure equalities ``h(x)``.

        Follows the official ``prob_k == 6`` block of ``cec20_func.m``, where
        ``h(:,k)`` maps to Python index ``k - 1`` and every ``x(:,i)`` maps to
        ``x[i - 1]``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Thirty-two raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + x[1] + x[2] + x[3] - 300.0
        hx[1] = x[5] - x[6] - x[7]
        hx[2] = x[8] - x[9] - x[10] - x[11]
        hx[3] = x[13] - x[14] - x[15] - x[16]
        hx[4] = x[17] - x[18] - x[19]
        hx[5] = x[4] * x[20] - x[5] * x[21] - x[8] * x[22]
        hx[6] = x[4] * x[23] - x[5] * x[24] - x[8] * x[25]
        hx[7] = x[4] * x[26] - x[5] * x[27] - x[8] * x[28]
        hx[8] = x[12] * x[29] - x[13] * x[30] - x[17] * x[31]
        hx[9] = x[12] * x[32] - x[13] * x[33] - x[17] * x[34]
        hx[10] = x[12] * x[35] - x[13] * x[36] - x[17] * x[37]
        hx[11] = x[0] / 3.0 + x[14] * x[30] - x[4] * x[20]
        hx[12] = x[0] / 3.0 + x[14] * x[33] - x[4] * x[23]
        hx[13] = x[0] / 3.0 + x[14] * x[36] - x[4] * x[26]
        hx[14] = x[1] / 3.0 + x[9] * x[22] - x[12] * x[29]
        hx[15] = x[1] / 3.0 + x[9] * x[25] - x[12] * x[32]
        hx[16] = x[1] / 3.0 + x[9] * x[28] - x[12] * x[35]
        hx[17] = x[2] / 3.0 + x[6] * x[21] + x[10] * x[22] + x[15] * x[30] + x[18] * x[31] - 30.0
        hx[18] = x[2] / 3.0 + x[6] * x[24] + x[10] * x[25] + x[15] * x[33] + x[18] * x[34] - 50.0
        hx[19] = x[2] / 3.0 + x[6] * x[27] + x[10] * x[28] + x[15] * x[36] + x[18] * x[37] - 30.0
        hx[20] = x[20] + x[23] + x[26] - 1.0
        hx[21] = x[21] + x[24] + x[27] - 1.0
        hx[22] = x[22] + x[25] + x[28] - 1.0
        hx[23] = x[29] + x[32] + x[35] - 1.0
        hx[24] = x[30] + x[33] + x[36] - 1.0
        hx[25] = x[31] + x[34] + x[37] - 1.0
        hx[26] = x[24]
        hx[27] = x[27]
        hx[28] = x[22]
        hx[29] = x[36]
        hx[30] = x[31]
        hx[31] = x[34]
        return hx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Thirty-two folded constraint values.
        """
        return equality_as_inequality(self.equalities(x), self.epsilon)
