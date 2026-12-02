#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PistonLeverProblem`` from ``pdo_2022``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Piston Lever Design Problem", bounds=((0.05, 500), (0.05, 500.0), (0.05, 120.0), (0.05, 500.0)), n_dims=4, n_cons=4)
class PistonLeverProblem(EngineerProblem):
    """[x1, x2, x3, x4] = [H, B, D, X]."""

    L: Final[int] = 240
    M_MAX: Final[float] = 1.8 * 10**6
    P: Final[int] = 1500
    Q: Final[int] = 10000
    THETA: Final[float] = np.pi / 4

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        L1 = np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        L2 = np.sqrt((x[3] * np.sin(self.THETA) + x[0]) ** 2 + (x[1] - x[3] * np.cos(self.THETA)) ** 2)
        f1 = 0.25 * np.pi * x[2] ** 2 * (L2 - L1)
        return np.array([f1])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        L1 = np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        L2 = np.sqrt((x[3] * np.sin(self.THETA) + x[0]) ** 2 + (x[1] - x[3] * np.cos(self.THETA)) ** 2)
        R = np.abs(-x[3] * (x[3] * np.sin(self.THETA) + x[0]) + x[0] * (x[1] - x[3] * np.cos(self.THETA))) / np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        F = np.pi * self.P * x[2] ** 2 / 4
        g1 = self.Q * self.L * np.cos(self.THETA) - R * F
        g2 = self.Q * (self.L - x[3]) - self.M_MAX
        g3 = 1.2 * (L2 - L1) - L1
        g4 = x[2] / 2 - x[1]
        return np.array([g1, g2, g3, g4])
