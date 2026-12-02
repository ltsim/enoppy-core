#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``VibratingPlatformProblem`` from ``moeosma_2023``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Vibrating platform design problem", bounds=((0.05, 0.5), (0.2, 0.5), (0.2, 0.6), (0.35, 0.5), (3, 6)), n_dims=5, n_objs=2, n_cons=5)
class VibratingPlatformProblem(EngineerProblem):
    """
    x = [d1, d2, d3, b, L] = [x0, x1, x2, x3, x4].

    Original Ref: On improving multiobjective genetic algorithms for design optimization

    Layer constants and ``f1 = -pi / (2 L^2) sqrt(|EI / mu|)`` follow the MOEOSMA authors' code
    (https://github.com/Shihong-Yin/MOEOSMA).
    """

    E1: Final[float] = 1.6
    E2: Final[int] = 70
    E3: Final[int] = 200
    RHO1: Final[int] = 100
    RHO2: Final[int] = 2770
    RHO3: Final[int] = 7780
    C1: Final[int] = 500
    C2: Final[int] = 1500
    C3: Final[int] = 800

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        d1, d2, d3, b, L = x
        EI = (2 * b / 3) * (self.E1 * d1**3 - self.E2 * (d1**3 - d2**3) - self.E3 * (d2**3 - d3**3))
        mu = 2 * b * (self.RHO1 * d1 - self.RHO2 * (d1 - d2) - self.RHO3 * (d2 - d3))
        f1 = -np.pi / (2 * L**2) * np.sqrt(np.abs(EI / mu))
        f2 = 2 * b * L * (self.C1 * d1 - self.C2 * (d1 - d2) - self.C3 * (d2 - d3))
        return np.array([f1, f2])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        d1, d2, d3, b, L = x
        mu = 2 * b * (self.RHO1 * d1 - self.RHO2 * (d1 - d2) - self.RHO3 * (d2 - d3))
        g1 = mu * L - 2800
        g2 = d1 - d2
        g3 = d2 - d1 - 0.15
        g4 = d2 - d3
        g5 = d3 - d2 - 0.01
        return np.array([g1, g2, g3, g4, g5])
