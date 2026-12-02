"""RC30 — Tension/Compression Spring Design (case 2) (RWCO 2020).

Minimizes the spring weight over two rounded variables and a discrete
wire-diameter index, subject to eight inequality constraints.

Ported from ``cec20_func.m`` (``prob_k == 30``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, sanitize_nonfinite


@define(name=RC_META[30][0], bounds=np.array([(0.51, 70.49), (0.6, 3.0), (0.51, 42.49)]), n_dims=3, n_cons=8, n_ineq_cons=8, f_global=F_GLOBAL[30])
class TensionCompressionSpringCase2DesignProblem(EngineerProblem):
    """Tension/compression spring design (case 2). [x1, x2, x3_index].

    ``x1`` (number of active coils) is rounded and ``x3`` indexes the wire
    diameter table ``d`` with MATLAB 1-based indexing.
    """

    #: Wire-diameter table ``d`` from the official MATLAB block (values kept verbatim).
    DIAMETERS: Final[np.ndarray] = Static[
        [
            0.009,
            0.0095,
            0.0104,
            0.0118,
            0.0128,
            0.0132,
            0.014,
            0.015,
            0.0162,
            0.0173,
            0.018,
            0.02,
            0.023,
            0.025,
            0.028,
            0.032,
            0.035,
            0.041,
            0.047,
            0.054,
            0.063,
            0.072,
            0.08,
            0.092,
            0.0105,
            0.12,
            0.135,
            0.148,
            0.162,
            0.177,
            0.192,
            0.207,
            0.225,
            0.244,
            0.263,
            0.283,
            0.307,
            0.331,
            0.362,
            0.394,
            0.4375,
            0.5,
        ]
    ]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round coils and index, clamp the diameter-table index, keep x2 continuous."""
        x = as_float(x)
        x[0] = np.round(x[0])
        x[2] = min(max(np.round(x[2]), 1), len(self.DIAMETERS))
        return x

    def _spring_state(self, x: np.ndarray) -> tuple[float, float, float, float, float]:
        """Compute (K, lf, sigp, cf) for an amended solution."""
        x1, x2 = x[0], x[1]
        x3 = self.DIAMETERS[int(x[2]) - 1]
        cf = (4 * x2 / x3 - 1) / (4 * x2 / x3 - 4) + 0.615 * x3 / x2
        K = 11.5e6 * x3**4 / (8 * x1 * x2**3)
        lf = 1000 / K + 1.05 * (x1 + 2) * x3
        sigp = 300 / K
        return x3, cf, K, lf, sigp

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = self.amend_position(x)
        with np.errstate(all="ignore"):
            x3, _cf, _K, _lf, _sigp = self._spring_state(x)
            f1 = (np.pi**2 * x[1] * x3**2 * (x[0] + 2)) / 4
        return sanitize_nonfinite(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = self.amend_position(x)
        x1, x2 = x[0], x[1]
        with np.errstate(all="ignore"):
            x3, cf, K, lf, sigp = self._spring_state(x)
            gx = np.zeros(8)
            gx[0] = (8000 * cf * x2) / (np.pi * x3**3) - 189000
            gx[1] = lf - 14
            gx[2] = 0.2 - x3
            gx[3] = x2 - 3
            gx[4] = 3 - x2 / x3
            gx[5] = sigp - 6
            gx[6] = sigp + 700 / K + 1.05 * (x1 + 2) * x3 - lf
            gx[7] = 1.25 - 700 / K
        return sanitize_nonfinite(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
