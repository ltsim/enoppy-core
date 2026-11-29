#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``CorrugatedBulkheadProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class CorrugatedBulkheadProblem(Engineer):
    """[x1, x2, x3, x4] = [width, depth, length, thickness]."""

    name = "Corrugated Bulkhead Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=6, bounds=[(0.0, 100), (0.0, 100.0), (0.0, 100.0), (0.0, 5.0)], f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 5.885 * x[3] * (x[0] + x[2]) / (x[0] + np.sqrt(np.abs(x[2] ** 2 - x[1] ** 2)))
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = -x[3] * x[2] * (0.4 * x[0] + x[2] / 6) + 8.94 * (x[0] + np.sqrt(np.abs(x[2] ** 2 - x[1] ** 2)))
        g2 = -x[3] * x[1] ** 2 * (0.2 * x[0] + x[2] / 12) + 2.2 * (8.94 * (x[0] + np.sqrt(np.abs(x[2] ** 2 - x[1] ** 2)))) ** (4.0 / 3)
        g3 = -x[3] + 0.0156 * x[0] + 0.15
        g4 = -x[3] + 0.0156 * x[2] + 0.15
        g5 = -x[3] + 1.05
        g6 = -x[2] + x[1]
        return np.array([g1, g2, g3, g4, g5, g6])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
