#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``WeldedBeamProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class WeldedBeamProblem(Engineer):
    """
    x = [x1, x2, x3, x4].

    WBD is subjected to 7 design constraints: shear stress, bending stress, x1 <= x4, cost limit, minimum weld size,
    deflection, and bar buckling load.
    variables: h=x1, l=x2, t=x3, b=x4
    l: length, h: height, t: thickness, b: weld thickness of the bar

    https://sci-hub.se/10.1016/s0166-3615(99)00046-9

    J follows the Coello (2000) form, also used by the CEC2021 RWMOP evaluator: the shear constraint is
    then active at the published optimum x = [0.205730, 3.470489, 9.036624, 0.205730], f = 1.72486.
    """

    name = "Welded Beam Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=7, bounds=[(0.1, 2.0), (0.1, 10.0), (0.1, 10.0), (0.1, 2.0)], f_penalty=f_penalty)
        self.xichma_max = 30000
        self.P = 6000
        self.L = 14
        self.delta_max = 0.25
        self.E = 30 * 10**6
        self.theta_max = 13600
        self.G = 12 * 10**6

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = x[0] ** 2 * x[1] * 1.10471 + 0.04811 * x[2] * x[3] * (14.0 + x[1])
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        Pc_X = 4.013 * self.E * np.sqrt(x[2] ** 2 * x[3] ** 6 / 36) / self.L**2 * (1.0 - x[2] * np.sqrt(self.E / (4 * self.G)) / (2 * self.L))
        J = 2 * (np.sqrt(2) * x[0] * x[1] * (x[1] ** 2 / 12 + ((x[0] + x[2]) / 2) ** 2))
        M = self.P * (self.L + x[1] / 2)
        R = np.sqrt(x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4)
        t2 = M * R / J
        t1 = self.P / (np.sqrt(2) * x[0] * x[1])
        t_X = np.sqrt(t1**2 + 2 * t1 * t2 * x[1] / (2 * R) + t2**2)
        xichma_X = 6 * self.P * self.L / (x[3] * x[2] ** 2)
        delta_X = 4 * self.P * self.L**3 / (self.E * x[2] ** 3 * x[3])
        g1 = t_X - self.theta_max
        g2 = xichma_X - self.xichma_max
        g3 = x[0] - x[3]
        g4 = 0.10471 * x[0] ** 2 + 0.04811 * x[2] * x[3] * (14.0 + x[1]) - 5.0
        g5 = 0.125 - x[0]
        g6 = delta_X - self.delta_max
        g7 = self.P - Pc_X
        return np.array([g1, g2, g3, g4, g5, g6, g7])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
