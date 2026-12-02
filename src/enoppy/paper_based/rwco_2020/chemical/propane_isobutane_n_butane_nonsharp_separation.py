"""RC07 — Propane, Isobutane, n-Butane Nonsharp Separation (RWCO 2020).

Minimizes a two-column utility cost built from a fitted polynomial in the
composition variables, subject to thirty-eight stream-balance, splitter, and
composition-closure equalities, over forty-eight variables.

Ported from ``cec20_func.m`` (``prob_k == 7``) of Kumar et al. (2020),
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
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality


def _rc07_box() -> tuple[np.ndarray, np.ndarray]:
    """Build the RC07 Cal_par bounds, then freeze them.

    ``Cal_par.m`` starts from the unit interval and writes single entries to it,
    so the arrays are assembled the same way. Doing that in the class body would
    leave a mutable constant shared by every instance; here the mutation ends
    before :class:`~enoppy.functions.Static` hands the box to the class.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        The read-only lower and upper bound vectors.
    """
    lower = np.zeros(48)
    lower[[23, 25, 27, 30]] = 0.849999
    upper = np.ones(48)
    upper[3] = 140.0
    upper[[24, 26, 31, 34, 36, 28]] = 30.0
    upper[[1, 2, 4, 12, 13, 14]] = 90.0
    upper[[0, 5, 6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 19]] = 35.0
    return Static[lower], Static[upper]


_RC07_LB, _RC07_UB = _rc07_box()


@define(
    name="Propane, Isobutane, n-Butane Nonsharp Separation",
    bounds=lambda cls: np.column_stack([cls._lb, cls._ub]),
    n_dims=48,
    n_cons=RC_META[7][2],
    n_eq_cons=38,
    n_ineq_cons=0,
    f_global=F_GLOBAL[7],
)
class PropaneIsobutaneNButaneNonsharpSeparationProblem(EngineerProblem):
    """Propane, Isobutane, n-Butane Nonsharp Separation (RC07), forty-eight variables.

    Minimizes a two-column utility cost built from a fitted polynomial in the
    composition variables, subject to thirty-eight stream-balance, splitter,
    and composition-closure equalities.
    """

    #: Utility-cost polynomial coefficients of the fitted two-column model.
    C: Final[np.ndarray] = Static[[[0.23947, 0.75835], [-0.0139904, -0.0661588], [0.0093514, 0.0338147], [0.0077308, 0.0373349], [-0.0005719, 0.0016371], [0.0042656, 0.0288996]]]

    #: Cal_par box: the unit interval with the composition and flow ranges overridden.
    _lb: Final[np.ndarray] = _RC07_LB
    _ub: Final[np.ndarray] = _RC07_UB

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the fitted two-column separation cost.

        Mirrors the coefficient matrix ``c`` of the official block: each column
        contributes a constant plus a bilinear expression in the recovery and
        composition variables.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        c = self.C
        f1 = (
            c[0, 0]
            + (c[1, 0] + c[2, 0] * x[23] + c[3, 0] * x[27] + c[4, 0] * x[32] + c[5, 0] * x[33]) * x[4]
            + c[0, 1]
            + (c[1, 1] + c[2, 1] * x[25] + c[3, 1] * x[30] + c[4, 1] * x[37] + c[5, 1] * x[38]) * x[12]
        )
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the raw thirty-eight stream and composition equalities ``h(x)``.

        Follows the official ``prob_k == 7`` block of ``cec20_func.m``, with
        every ``x(:,i)`` mapped to ``x[i - 1]``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Thirty-eight raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + x[1] + x[2] + x[3] - 300.0
        hx[1] = x[5] - x[6] - x[7]
        hx[2] = x[8] - x[9] - x[10] - x[11]
        hx[3] = x[13] - x[14] - x[15] - x[16]
        hx[4] = x[17] - x[18] - x[19]
        hx[5] = x[5] * x[20] - x[23] * x[24]
        hx[6] = x[13] * x[21] - x[25] * x[26]
        hx[7] = x[8] * x[22] - x[27] * x[28]
        hx[8] = x[17] * x[29] - x[30] * x[31]
        hx[9] = x[24] - x[4] * x[32]
        hx[10] = x[28] - x[4] * x[33]
        hx[11] = x[34] - x[4] * x[35]
        hx[12] = x[36] - x[12] * x[37]
        hx[13] = x[26] - x[12] * x[38]
        hx[14] = x[31] - x[12] * x[39]
        hx[15] = x[24] - x[5] * x[20] - x[8] * x[40]
        hx[16] = x[28] - x[5] * x[41] - x[8] * x[22]
        hx[17] = x[34] - x[5] * x[42] - x[8] * x[43]
        hx[18] = x[36] - x[13] * x[44] - x[17] * x[45]
        hx[19] = x[26] - x[13] * x[21] - x[17] * x[46]
        hx[20] = x[31] - x[13] * x[47] - x[17] * x[29]
        hx[21] = x[0] / 3.0 + x[14] * x[44] - x[24]
        hx[22] = x[0] / 3.0 + x[14] * x[21] - x[28]
        hx[23] = x[0] / 3.0 + x[14] * x[47] - x[34]
        hx[24] = x[1] / 3.0 + x[9] * x[40] - x[36]
        hx[25] = x[1] / 3.0 + x[9] * x[22] - x[26]
        hx[26] = x[1] / 3.0 + x[9] * x[43] - x[31]
        hx[27] = x[2] / 3.0 + x[6] * x[20] + x[10] * x[40] + x[15] * x[44] + x[18] * x[45] - 30.0
        hx[28] = x[2] / 3.0 + x[6] * x[41] + x[10] * x[22] + x[15] * x[21] + x[18] * x[46] - 50.0
        hx[29] = x[2] / 3.0 + x[6] * x[42] + x[10] * x[43] + x[15] * x[47] + x[18] * x[29] - 30.0
        hx[30] = x[32] + x[33] + x[35] - 1.0
        hx[31] = x[20] + x[41] + x[42] - 1.0
        hx[32] = x[40] + x[22] + x[43] - 1.0
        hx[33] = x[37] + x[38] + x[39] - 1.0
        hx[34] = x[44] + x[21] + x[47] - 1.0
        hx[35] = x[45] + x[46] + x[29] - 1.0
        hx[36] = x[42]
        hx[37] = x[45]
        return hx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Thirty-eight folded constraint values.
        """
        return equality_as_inequality(self.equalities(x), self.epsilon)
