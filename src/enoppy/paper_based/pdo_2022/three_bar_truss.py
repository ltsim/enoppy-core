#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ThreeBarTrussProblem`` from ``pdo_2022``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Three Bar Truss Design Problem", bounds=((0.0, 1.0), (0.0, 1.0)), n_dims=2, n_cons=3)
class ThreeBarTrussProblem(EngineerProblem):
    """
    Minimize three-bar structure weight subject to supporting a total load P acting vertically downwards.

    [x1, x2]
    """

    L: Final[int] = 100
    P: Final[int] = 2
    XICHMA: Final[int] = 2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (2 * np.sqrt(2) * x[0] + x[1]) * self.L
        return np.array([f1])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = (np.sqrt(2) * x[0] + x[1]) / (np.sqrt(2) * x[0] ** 2 + 2 * x[0] * x[1]) * self.P - self.XICHMA
        g2 = x[1] * self.P / (np.sqrt(x[0] ** 2 + 2 * x[0] * x[1])) - self.XICHMA
        g3 = self.P / (np.sqrt(2) * x[1] + x[0]) - self.XICHMA
        return np.array([g1, g2, g3])
