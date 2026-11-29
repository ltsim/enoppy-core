#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``SpeedReducerProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class SpeedReducerProblem(Engineer):
    """
    x = [x1, x2, x3, x4, x5, x6, x7] = [b, m, z, l1, l2, d1, d2].

    g10 = f2 - 1100 and g11 = stress - 850, as in the MOEOSMA authors' code
    (https://github.com/Shihong-Yin/MOEOSMA).
    """

    name = "Speed Reducer Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(
            n_dims=7, n_objs=2, n_cons=11, bounds=[(2.6, 3.6), (0.7, 0.8), (17, 28), (7.3, 8.3), (7.3, 8.3), (2.9, 3.9), (5.0, 5.5)], epsilon=1e-4, f_penalty=f_penalty
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (
            0.7854 * x[0] * x[1] ** 2 * (14.9334 * x[2] + 3.3333 * x[2] ** 2 - 43.0934)
            - 1.508 * x[0] * (x[5] ** 2 + x[6] ** 2)
            + 0.7854 * (x[3] * x[5] ** 2 + x[4] * x[6] ** 2)
            + 7.4777 * (x[5] ** 3 + x[6] ** 3)
        )
        f2 = np.sqrt((745 * x[3] / (x[1] * x[2])) ** 2 + 16.9 * 10**6) / (0.1 * x[5] ** 3)
        return np.array([f1, f2])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = 27 / (x[0] * x[2] * x[1] ** 2) - 1
        g2 = 397.5 / (x[0] * x[1] ** 2 * x[2] ** 2) - 1
        g3 = 1.93 * x[3] ** 3 / (x[1] * x[2] * x[5] ** 4) - 1
        g4 = 1.93 * x[4] ** 3 / (x[1] * x[2] * x[6] ** 4) - 1
        g5 = x[1] * x[2] / 40 - 1
        g6 = x[0] / (12 * x[1]) - 1
        g7 = 5 * x[1] / x[0] - 1
        g8 = (1.5 * x[5] + 1.9) / x[3] - 1
        g9 = (1.1 * x[6] + 1.9) / x[4] - 1
        g10 = np.sqrt((745 * x[3] / (x[1] * x[2])) ** 2 + 16.9 * 10**6) / (0.1 * x[5] ** 3) - 1100
        g11 = np.sqrt((745 * x[4] / (x[1] * x[2])) ** 2 + 157.5 * 10**6) / (0.1 * x[6] ** 3) - 850
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11])

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[2] = int(x[2])
        return x

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
