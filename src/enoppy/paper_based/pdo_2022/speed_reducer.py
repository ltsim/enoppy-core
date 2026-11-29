#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``SpeedReducerProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class SpeedReducerProblem(Engineer):
    """
    Depicts a gearbox that sits between the propeller and engine of an aeroplane.

    [x1, x2, x3, x4, x5, x6, x7] = [b, m, z, l1, l2, d1, d2].
    """

    name = "Speed Reducer Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(
            n_dims=7, n_objs=1, n_cons=11, bounds=[(2.6, 3.6), (0.7, 0.8), (17, 28.99), (7.3, 8.3), (7.3, 8.3), (2.9, 3.9), (5.0, 5.5)], epsilon=1e-4, f_penalty=f_penalty
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (
            0.7854 * x[0] * x[1] ** 2 * (3.3333 * x[2] ** 2 + 14.9334 * x[2] - 43.0934)
            - 1.508 * x[0] * (x[5] ** 2 + x[6] ** 2)
            + 7.4777 * (x[5] ** 3 + x[6] ** 3)
            + 0.7854 * (x[3] * x[5] ** 2 + x[4] * x[6] ** 2)
        )
        return np.array([f1])

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[2] = int(x[2])
        return x

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = 27.0 / (x[0] * x[1] ** 2 * x[2]) - 1
        g2 = 397.5 / (x[0] * x[1] ** 2 * x[2] ** 2) - 1
        g3 = 1.93 * x[3] ** 2 / (x[1] * x[5] ** 4 * x[2]) - 1
        g4 = 1.93 * x[4] ** 2 / (x[1] * x[6] ** 4 * x[2]) - 1
        g5 = np.sqrt((745 * x[3] / (x[1] * x[2])) ** 2 + 16 * 10**6) / (110 * x[5] ** 3) - 1
        g6 = np.sqrt((745 * x[4] / (x[1] * x[2])) ** 2 + 157.5 * 10**6) / (85 * x[6] ** 3) - 1
        g7 = x[1] * x[2] / 40 - 1
        g8 = 5 * x[1] / x[0] - 1
        g9 = x[0] / (12.0 * x[1]) - 1
        g10 = (1.5 * x[5] + 1.9) / x[3] - 1
        g11 = (1.1 * x[6] + 1.9) / x[4] - 1
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
