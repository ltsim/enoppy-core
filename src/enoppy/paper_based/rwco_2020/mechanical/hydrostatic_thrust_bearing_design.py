"""RC25 — Hydro-Static Thrust Bearing Design (RWCO 2020).

Minimizes the power-loss function of a hydro-static thrust bearing over its
inner/outer radii, oil viscosity and flow rate, subject to seven inequalities.

Ported from ``cec20_func.m`` (``prob_k == 25``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, sanitize_nonfinite


@define(name=RC_META[25][0], bounds=np.array([(1, 16), (1, 16), (1e-06, 16 * 1e-06), (1, 16)]), n_dims=4, n_cons=7, n_ineq_cons=7, f_global=F_GLOBAL[25])
class HydrostaticThrustBearingDesignProblem(EngineerProblem):
    """Hydro-static thrust bearing design problem. [R, Ro, mu, Q]."""

    GAMMA: Final[float] = 0.0307
    C: Final[float] = 0.5
    NN: Final[float] = -3.55
    C1: Final[float] = 10.04
    WS: Final[int] = 101000
    PMAX: Final[int] = 1000
    DELTMAX: Final[int] = 50
    HMIN: Final[float] = 0.001
    GG: Final[float] = 386.4
    N: Final[int] = 750

    def _bearing_state(self, x: np.ndarray) -> tuple[float, float, float, float, float]:
        """Compute the intermediate bearing quantities (delT, Ef, h, Po, W)."""
        R, Ro, mu, Q = as_float(x)
        P = (np.log10(np.log10(8.122e6 * mu + 0.8)) - self.C1) / self.NN
        delT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.GAMMA * self.C * delT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 / 4 - Ro**4 / 4) - 1e-5
        Po = (6 * mu * Q / (np.pi * h**3)) * np.log(R / Ro)
        W = np.pi * Po / 2 * (R**2 - Ro**2) / (np.log(R / Ro) - 1e-5)
        return delT, Ef, h, Po, W

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        Q = x[3]
        with np.errstate(all="ignore"):
            _, Ef, _, Po, _ = self._bearing_state(x)
            f1 = (Q * Po / 0.7 + Ef) / 12
        return sanitize_nonfinite(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        R, Ro, _mu, Q = x
        with np.errstate(all="ignore"):
            delT, _, h, Po, W = self._bearing_state(x)
            gx = np.zeros(7)
            gx[0] = self.WS - W
            gx[1] = Po - self.PMAX
            gx[2] = delT - self.DELTMAX
            gx[3] = self.HMIN - h
            gx[4] = Ro - R
            gx[5] = self.GAMMA / (self.GG * Po) * (Q / (2 * np.pi * R * h)) - 0.001
            gx[6] = W / (np.pi * (R**2 - Ro**2) + 1e-5) - 5000
        return sanitize_nonfinite(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
