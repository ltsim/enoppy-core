"""RC23 — Step-Cone Pulley Problem (RWCO 2020).

Minimizes the weight of a step-cone pulley over four pulley diameters and
the belt width subject to three equal-center-distance equalities and eight
power-transmission inequalities.

Ported from ``cec20_func.m`` (``prob_k == 23``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, equality_as_inequality


@define(name=RC_META[23][0], bounds=np.array([(0, 60.0), (0, 60.0), (0, 90.0), (0, 90.0), (0, 90.0)]), n_dims=5, n_cons=11, n_eq_cons=3, n_ineq_cons=8, f_global=F_GLOBAL[23])
class StepConePulleyProblem(EngineerProblem):
    """Step-cone pulley problem. [x1, x2, x3, x4, x5]."""

    N: Final[int] = 350
    N1: Final[int] = 750
    N2: Final[int] = 450
    N3: Final[int] = 250
    N4: Final[int] = 150
    RHO: Final[int] = 7200
    A: Final[int] = 3
    MU: Final[float] = 0.35
    S: Final[float] = 1750000.0
    T: Final[float] = 0.008

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        d1, d2, d3, d4, w = x * 1e-3
        f1 = (
            self.RHO
            * w
            * np.pi
            / 4
            * (d1**2 * (1 + (self.N1 / self.N) ** 2) + d2**2 * (1 + (self.N2 / self.N) ** 2) + d3**2 * (1 + (self.N3 / self.N) ** 2) + d4**2 * (1 + (self.N4 / self.N) ** 2))
        )
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the raw equality constraint values h(x)."""
        x = as_float(x)
        d1, d2, d3, d4 = x[:4] * 1e-3
        C1 = np.pi * d1 / 2 * (1 + self.N1 / self.N) + (self.N1 / self.N - 1) ** 2 * d1**2 / (4 * self.A) + 2 * self.A
        C2 = np.pi * d2 / 2 * (1 + self.N2 / self.N) + (self.N2 / self.N - 1) ** 2 * d2**2 / (4 * self.A) + 2 * self.A
        C3 = np.pi * d3 / 2 * (1 + self.N3 / self.N) + (self.N3 / self.N - 1) ** 2 * d3**2 / (4 * self.A) + 2 * self.A
        C4 = np.pi * d4 / 2 * (1 + self.N4 / self.N) + (self.N4 / self.N - 1) ** 2 * d4**2 / (4 * self.A) + 2 * self.A
        return np.array([C1 - C2, C1 - C3, C1 - C4])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
        d1, d2, d3, d4, w = x * 1e-3
        ratios = np.array([self.N1 / self.N, self.N2 / self.N, self.N3 / self.N, self.N4 / self.N])
        diam = np.array([d1, d2, d3, d4])
        speeds = np.array([self.N1, self.N2, self.N3, self.N4], dtype=float)
        args = np.clip((ratios - 1) * diam / (2 * self.A), -1.0, 1.0)
        ang = np.pi - 2 * np.arcsin(args)
        Rk = np.exp(self.MU * ang)
        Pk = self.S * self.T * w * (1 - np.exp(-self.MU * ang)) * np.pi * diam * speeds / 60
        gx = np.zeros(8)
        gx[:4] = -Rk + 2
        gx[4:] = -Pk + (0.75 * 745.6998)
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        hx_values = equality_as_inequality(self.equalities(x).ravel(), self.epsilon)
        gx_values = self.inequalities(x).ravel()
        return np.concatenate((hx_values, gx_values))
