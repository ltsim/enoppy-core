#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``CompressionSpringProblem`` from ``pdo_2022``."""

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Compression Spring Design Problem", bounds=((0.05, 2.0), (0.25, 1.3), (2.0, 15.0)), n_dims=3, n_cons=4)
class CompressionSpringProblem(EngineerProblem):
    """
    x = [x1, x2, x3, x4].

    CSD aims to minimize the weight of a tension/compression spring given the values of 3 parameters:
        the wire diameter (d=x1), number of active coils (P=x3), and mean coil diameter (D=x2).

    https://sci-hub.se/10.1016/s0166-3615(99)00046-9
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (x[2] + 2) * x[1] * x[0] ** 2
        return np.array([f1])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = 1 - x[1] ** 3 * x[2] / (71785 * x[0] ** 4)
        g2 = (4 * x[1] ** 2 - x[0] * x[1]) / (12566 * (x[2] * x[0] ** 3 - x[0] ** 4)) + 1.0 / (5108 * x[0] ** 2) - 1
        g3 = 1 - 140.45 * x[0] / (x[1] ** 2 * x[2])
        g4 = (x[0] + x[1]) / 1.5 - 1
        return np.array([g1, g2, g3, g4])
