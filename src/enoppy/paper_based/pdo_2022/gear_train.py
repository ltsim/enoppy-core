#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``GearTrainProblem`` from ``pdo_2022``."""

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Gear Train Design Problem", bounds=((12, 60.99), (12, 60.99), (12, 60.99), (12, 60.99)), n_dims=4)
class GearTrainProblem(EngineerProblem):
    """
    Unconstrained discrete design optimization problem.

        [x1, x2, x3, x4] = [n_A, n_B, n_C, n_D].
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (1.0 / 6.931 - x[2] * x[1] / (x[0] * x[3])) ** 2
        return np.array([f1])

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        return np.asarray(x, int)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return np.array([])
