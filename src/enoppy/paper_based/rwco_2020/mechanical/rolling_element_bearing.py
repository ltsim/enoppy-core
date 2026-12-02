"""RC28 — Rolling Element Bearing (RWCO 2020).

Maximizes the dynamic load capacity of a rolling element bearing over ten
geometric ratios (expressed as a minimization of its negative form here),
subject to nine inequality constraints.

Ported from ``cec20_func.m`` (``prob_k == 28``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, sanitize_nonfinite


@define(
    name=RC_META[28][0],
    bounds=np.array([(125, 150), (10.5, 31.5), (4.51, 50.49), (0.515, 0.6), (0.515, 0.6), (0.4, 0.5), (0.6, 0.7), (0.3, 0.4), (0.02, 0.1), (0.6, 0.85)]),
    n_dims=10,
    n_cons=9,
    n_ineq_cons=9,
    f_global=F_GLOBAL[28],
)
class RollingElementBearingProblem(EngineerProblem):
    """Rolling element bearing design problem. [Dm, Db, Z, fi, fo, KDmin, KDmax, eps, e, chi].

    ``Z`` (number of rolling elements) is rounded inside the evaluator.
    """

    #: Pitch diameter ``D`` of the official block.
    D: Final[int] = 160
    #: Ball diameter ``d``; spelled out so the upper-case name does not fold into ``D``.
    D_BALL: Final[int] = 90
    #: Ball width ``Bw``.
    BW: Final[int] = 30

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round the integer number of rolling elements."""
        x = as_float(x)
        x[2] = np.round(x[2])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = self.amend_position(x)
        Dm, Db, Z = x[0], x[1], x[2]
        fi, fo = x[3], x[4]
        D, d = self.D, self.D_BALL
        with np.errstate(all="ignore"):
            T = D - d - 2 * Db
            arg = ((D - d) * 0.5 - 0.75 * T) ** 2 + (0.5 * D - 0.25 * T - Db) ** 2 - (0.5 * d + 0.25 * T) ** 2
            den = 2 * (0.5 * (D - d) - 0.75 * T) * (0.5 * D - 0.25 * T - Db)
            2 * np.pi - 2 * np.arccos(arg / den)
            gamma = Db / Dm
            fc = (
                37.91
                * (1 + (1.04 * ((1 - gamma) / (1 + gamma)) ** 1.72 * (fi * (2 * fo - 1) / (fo * (2 * fi - 1))) ** 0.41) ** (10 / 3)) ** (-0.3)
                * (gamma**0.3 * (1 - gamma) ** 1.39 / (1 + gamma) ** (1 / 3))
                * (2 * fi / (2 * fi - 1)) ** 0.41
            )
            f1 = fc * Z ** (2 / 3) * Db**1.8
            if Db > 25.4:
                f1 = 3.647 * fc * Z ** (2 / 3) * Db**1.4
        return sanitize_nonfinite(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = self.amend_position(x)
        Dm, Db, Z = x[0], x[1], x[2]
        fi, fo, KDmin, KDmax, eps, e, chi = x[3:]
        D, d, Bw = self.D, self.D_BALL, self.BW
        with np.errstate(all="ignore"):
            T = D - d - 2 * Db
            num = ((D - d) * 0.5 - 0.75 * T) ** 2 + (0.5 * D - 0.25 * T - Db) ** 2 - (0.5 * d + 0.25 * T) ** 2
            den = 2 * (0.5 * (D - d) - 0.75 * T) * (0.5 * D - 0.25 * T - Db)
            phi_o = 2 * np.pi - 2 * np.arccos(num / den)
            arg = np.clip(Db / Dm, -1.0, 1.0)
            gx = np.zeros(9)
            gx[0] = Z - 1 - phi_o / (2 * np.arcsin(arg))
            gx[1] = KDmin * (D - d) - 2 * Db
            gx[2] = 2 * Db - KDmax * (D - d)
            gx[3] = chi * Bw - Db
            gx[4] = 0.5 * (D + d) - Dm
            gx[5] = Dm - (0.5 + e) * (D + d)
            gx[6] = eps * Db - 0.5 * (D - Dm - Db)
            gx[7] = 0.515 - fi
            gx[8] = 0.515 - fo
        return sanitize_nonfinite(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
