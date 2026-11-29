#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``TubularColumnProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class TubularColumnProblem(Engineer):
    """
    [x1, x2] = [d, t].

    https://apmonitor.com/me575/index.php/Main/TubularColumn
    """

    name = "Tubular Column Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=2, n_objs=1, n_cons=6, bounds=[(2.0, 14.0), (0.2, 0.8)], f_penalty=f_penalty)
        self.xichma_y = 450
        self.E = 0.65 * 10**6
        self.P = 2300
        self.pro = 0.002
        self.L = 300

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 9.8 * x[0] * x[1] + 2 * x[0]
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = self.P / (np.pi * x[0] * x[1] * self.xichma_y) - 1
        g2 = (8 * self.P * self.L**2) / (np.pi**3 * self.E * x[0] * x[1] * (x[0] ** 2 + x[1] ** 2)) - 1
        g3 = 2.0 / x[0] - 1
        g4 = x[0] / 14 - 1
        g5 = 0.2 / x[1] - 1
        g6 = x[1] / 8 - 1
        return np.array([g1, g2, g3, g4, g5, g6])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
