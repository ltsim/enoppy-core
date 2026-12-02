#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``TubularColumnProblem`` from ``pdo_2022``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Tubular Column Design Problem", bounds=((2.0, 14.0), (0.2, 0.8)), n_dims=2, n_cons=6)
class TubularColumnProblem(EngineerProblem):
    """
    [x1, x2] = [d, t].

    https://apmonitor.com/me575/index.php/Main/TubularColumn
    """

    #: Material and load constants of the formulation.
    XICHMA_Y: Final[int] = 450
    E: Final[float] = 0.65 * 10**6
    P: Final[int] = 2300
    L: Final[int] = 300

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 9.8 * x[0] * x[1] + 2 * x[0]
        return np.array([f1])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = self.P / (np.pi * x[0] * x[1] * self.XICHMA_Y) - 1
        g2 = (8 * self.P * self.L**2) / (np.pi**3 * self.E * x[0] * x[1] * (x[0] ** 2 + x[1] ** 2)) - 1
        g3 = 2.0 / x[0] - 1
        g4 = x[0] / 14 - 1
        g5 = 0.2 / x[1] - 1
        g6 = x[1] / 8 - 1
        return np.array([g1, g2, g3, g4, g5, g6])
