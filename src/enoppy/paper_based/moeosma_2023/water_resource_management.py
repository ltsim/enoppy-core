#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``WaterResourceManagementProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class WaterResourceManagementProblem(Engineer):
    """
    x =  [x1, x2, x3].

    Original Ref:
    """

    name = "Water resource management problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=3, n_objs=5, n_cons=7, bounds=[(0.01, 0.45), (0.01, 0.1), (0.01, 0.1)], f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 106780.37 * (x[1] + x[2]) + 61704.67
        f2 = 3000 * x[0]
        f3 = 30570 * 2289 * x[1] / (0.06 * 2289) ** 0.65
        f4 = 250 * 2289 * np.exp(2.74 - 39.75 * x[1] + 9.9 * x[2])
        f5 = 25 * (1.39 / (x[0] * x[1]) + 4940 * x[2] - 80)
        return np.array([f1, f2, f3, f4, f5])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        t = x[0] * x[1]
        g1 = 4.94 * x[2] + 0.00139 / t - 1.08
        g2 = 1.082 * x[2] + 0.000306 / t - 1.0986
        g3 = 49408.24 * x[2] + 12.307 / t - 54051.02
        g4 = 8046.33 * x[2] + 2.098 / t - 16696.71
        g5 = 7883.39 * x[2] + 2.138 / t - 10705.04
        g6 = 1721.26 * x[2] + 0.417 * t - 2136.54
        g7 = 631.13 * x[2] + 0.164 / t - 604.48
        return np.array([g1, g2, g3, g4, g5, g6, g7])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
