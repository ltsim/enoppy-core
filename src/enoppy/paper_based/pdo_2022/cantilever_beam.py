#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``CantileverBeamProblem`` from ``pdo_2022``."""

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Cantilever Beam Design Problem", bounds=[(0.01, 100.0)] * 5, n_dims=5, n_cons=1)
class CantileverBeamProblem(EngineerProblem):
    """
    Minimize a cantilever beam's weight.

        [x1, x2, x3, x4, x5].
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 0.0624 * np.sum(x)
        return np.array([f1])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = 61.0 / x[0] ** 3 + 37.0 / x[1] ** 3 + 19.0 / x[2] ** 3 + 7.0 / x[3] ** 3 + 1.0 / x[4] ** 3 - 1
        return np.array([g1])
