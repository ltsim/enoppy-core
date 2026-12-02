#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``HydrostaticThrustBearingProblem`` from ``moeosma_2023``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Hydrostatic thrust bearing design problem", bounds=((1.0, 16.0), (1.0, 16.0), (1e-06, 1.6e-05), (1.0, 16.0)), n_dims=4, n_objs=2, n_cons=7)
class HydrostaticThrustBearingProblem(EngineerProblem):
    """x = [x1, x2, x3, x4] = [R, R0, mu, Q]."""

    GAMMA: Final[float] = 0.0307
    G: Final[float] = 386.4
    #: Rotational speed in rpm, the authors' ``N``.
    N: Final[int] = 750
    WS: Final[int] = 101000
    PMAX: Final[int] = 1000
    DELTATMAX: Final[int] = 50
    HMIN: Final[float] = 0.001
    C: Final[float] = 0.5
    C1: Final[float] = 10.04
    #: Load-flow exponent ``n``; spelled out so the upper-case name does not fold into ``N``.
    N_EXPONENT: Final[float] = -3.55

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        R, R0, mu, Q = x
        P0 = 6 * mu * Q
        P = (np.log10(np.log10(8.122 * 10**6 * mu + 0.8)) - self.C1) / self.N_EXPONENT
        DeltaT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.GAMMA * self.C * DeltaT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 - R0**4) / 4
        f1 = 1.0 / 12 * (Q * P0 / 0.7 + Ef)
        f2 = self.GAMMA / (self.G * P0) * (Q / (2 * np.pi * R * h))
        return np.array([f1, f2])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        R, R0, mu, Q = x
        P0 = 6 * mu * Q * np.log(R / R0)
        W = np.pi * P0 / 2
        P = (np.log10(np.log10(8.122 * 10**6 * mu + 0.8)) - self.C1) / self.N_EXPONENT
        DeltaT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.GAMMA * self.C * DeltaT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 - R0**4) / 4
        g1 = self.WS - W
        g2 = P0 - self.PMAX
        g3 = DeltaT - self.DELTATMAX
        g4 = self.HMIN - h
        g5 = R0 - R
        g6 = self.GAMMA / (self.G * P0) * (Q / (2 * np.pi * R * h)) - 0.001
        g7 = W / (np.pi * (R**2 - R0**2)) - 5000
        return np.array([g1, g2, g3, g4, g5, g6, g7])
