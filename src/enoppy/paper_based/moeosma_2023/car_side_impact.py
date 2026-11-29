#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``CarSideImpactProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class CarSideImpactProblem(Engineer):
    """
    x = [x1, x2, x3, x4, x5, x6, x7].

    Original Ref:
    """

    name = "Car side impact design problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(
            n_dims=7, n_objs=3, n_cons=10, bounds=[(0.5, 1.5), (0.45, 1.35), (0.5, 1.5), (0.5, 1.5), (0.875, 2.625), (0.4, 1.2), (0.4, 1.2)], epsilon=1e-4, f_penalty=f_penalty
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        c1 = np.array([4.90, 6.67, 6.98, 4.01, 1.78, 1e-5, 2.73])
        V_mbp = 10.58 - 0.67275 * x[1] - 0.674 * x[0] * x[1]
        V_fd = 16.45 - 0.489 * x[2] * x[6] - 0.843 * x[4] * x[5]
        f1 = np.dot(c1, x) + 1.98
        f2 = 4.72 - 0.19 * x[1] * x[2] - 0.5 * x[3]
        f3 = 0.5 * (V_mbp + V_fd)
        return np.array([f1, f2, f3])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        V_mbp = 10.58 - 0.67275 * x[1] - 0.674 * x[0] * x[1]
        V_fd = 16.45 - 0.489 * x[2] * x[6] - 0.843 * x[4] * x[5]
        g1 = 1.16 - 0.0092928 * x[2] - 0.3717 * x[1] * x[3] - 1
        g2 = 0.261 - 0.06486 * x[0] + 0.0154464 * x[5] - 0.0159 * x[0] * x[1] - 0.019 * x[1] * x[6] + 0.0144 * x[2] * x[4] - 0.32
        g3 = 0.214 - 0.0587118 * x[0] + 0.018 * x[1] ** 2 + 0.030408 * x[2] + 0.00817 * x[4] + 0.03099 * x[1] * x[5] - 0.018 * x[1] * x[6] - 0.00364 * x[4] * x[5] - 0.32
        g4 = 0.74 - 0.61 * x[1] + 0.227 * x[1] ** 2 - 0.031296 * x[2] - 0.031872 * x[6] - 0.32
        g5 = 28.98 + 3.818 * x[2] + 1.27296 * x[5] - 2.68065 * x[6] - 4.2 * x[0] * x[1] - 32
        g6 = 33.86 - 3.795 * x[1] + 2.95 * x[2] - 3.4431 * x[6] - 5.057 * x[0] * x[1] + 1.45728 - 32
        g7 = 46.36 - 4.4505 * x[0] - 9.9 * x[1] - 32
        g8 = 4.72 - 0.19 * x[1] * x[2] - 0.5 * x[3] - 4
        g9 = V_mbp - 9.9
        g10 = V_fd - 15.7
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
