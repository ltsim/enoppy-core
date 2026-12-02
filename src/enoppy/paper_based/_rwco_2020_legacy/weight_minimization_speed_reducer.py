#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``WeightMinimizationSpeedReducerProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class WeightMinimizationSpeedReducerProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2,..., x7]
    Weight minimization of a speed reducer.
    """

    name = "Weight minimization of a speed reducer (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(
            n_dims=7,
            n_objs=1,
            n_cons=11,
            n_ineq_cons=11,
            bounds=np.array([(2.6, 3.6), (0.7, 0.8), (17, 28), (7.3, 8.3), (7.3, 8.3), (2.9, 3.9), (5, 5.5)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (
            0.7854 * x[0] * x[1] ** 2 * (3.3333 * x[2] ** 2 + 14.9334 * x[2] - 43.0934)
            - 1.508 * x[0] * (x[5] ** 2 + x[6] ** 2)
            + 7.477 * (x[5] ** 3 + x[6] ** 3)
            + 0.7854 * (x[3] * x[5] ** 2 + x[4] * x[6] ** 2)
        )
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        g1 = -x[0] * x[1] ** 2 * x[2] + 27
        g2 = -x[0] * x[1] ** 2 * x[2] ** 2 + 397.5
        g3 = -x[1] * x[5] ** 4 * x[2] * x[3] ** (-3) + 1.93
        g4 = -x[1] * x[6] ** 4 * x[2] / x[4] ** 3 + 1.93
        g5 = 10 * x[5] ** (-3) * np.sqrt(16.91 * 10**6 + (745 * x[3] / (x[1] * x[2])) ** 2) - 1100
        g6 = 10 * x[6] ** (-3) * np.sqrt(157.5 * 10**6 + (745 * x[4] / (x[1] * x[2])) ** 2) - 850
        g7 = x[1] * x[2] - 40
        g8 = -x[0] / x[1] + 5
        g9 = x[0] / x[1] - 12
        g10 = 1.5 * x[5] - x[3] + 1.9
        g11 = 1.1 * x[6] - x[4] + 1.9
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
