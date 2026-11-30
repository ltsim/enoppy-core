#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PressureVesselProblem`` from ``pdo_2022``."""

import numpy as np

from enoppy.engineer import Engineer


class PressureVesselProblem(Engineer):
    """
    x = [x1, x2, x3, x4].

    Variables: the inner radius (R=x3), the thickness of the head (Th=x2),
        the length of the cylindrical section of the vessel (L=x4), and the thickness of the shell (Ts=x1)

    https://sci-hub.se/10.1115/1.2912596
    """

    name = "Pressure Vessel Design Problem"

    _n_dims = 4
    _n_cons = 4
    _bounds = ((0.0, 99.0), (0.0, 99.0), (10.0, 200.0), (10.0, 200.0))

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 0.6224 * x[2] * x[0] * x[3] + 1.7781 * x[2] ** 2 * x[1] + 3.1611 * x[0] ** 2 * x[3] + 19.8621 * x[2] * x[0] ** 2
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = -x[0] + 0.0193 * x[2]
        g2 = -x[2] + 0.00954 * x[2]
        g3 = -np.pi * x[1] ** 2 * x[3] - 4.0 / 3 * np.pi * x[2] ** 3 + 750 * 1728
        g4 = -240 + x[3]
        return np.array([g1, g2, g3, g4])
