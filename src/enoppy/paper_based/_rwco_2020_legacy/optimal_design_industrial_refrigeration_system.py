#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``OptimalDesignIndustrialRefrigerationSystemProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class OptimalDesignIndustrialRefrigerationSystemProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2,..., x14]
    Optimal design of industrial refrigeration system.
    """

    name = "Optimal design of industrial refrigeration system (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(n_dims=14, n_objs=1, n_cons=15, n_ineq_cons=15, bounds=np.array([(0.001, 5.0)] * 14), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (
            63098.88 * x[1] * x[3] * x[11]
            + 5441.5 * x[1] ** 2 * x[11]
            + 115055.5 * x[1] ** 1.664 * x[5]
            + 6172.27 * x[1] ** 2 * x[5]
            + 63098.88 * x[0] * x[2] * x[10]
            + 5441.5 * x[0] ** 2 * x[10]
            + 115055.5 * x[0] ** 1.664 * x[4]
            + 6172.27 * x[0] ** 2 * x[4]
            + 140.53 * x[0] * x[10]
            + 281.29 * x[2] * x[10]
            + 70.26 * x[0] ** 2
            + 281.29 * x[0] * x[2]
            + 281.29 * x[2] ** 2
            + 14437 * x[7] ** 1.8812 * x[11] ** 0.3424 * x[9] * x[13] ** (-1) * x[0] ** 2 * x[6] * x[8] ** (-1)
            + 20470.2 * x[6] ** (2.893) * x[10] ** 0.316 * x[0] ** 2
        )
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 1.524 * x[6] ** (-1) - 1
        gx[1] = 1.524 * x[7] ** (-1) - 1
        gx[2] = 0.07789 * x[0] - 2 * x[6] ** (-1) * x[8] - 1
        gx[3] = 7.05305 * x[8] ** (-1) * x[0] ** 2 * x[9] * x[7] ** (-1) * x[1] ** (-1) * x[13] ** (-1) - 1
        gx[4] = 0.0833 / x[12] * x[13] - 1
        gx[5] = 0.04771 * x[9] * x[7] ** 1.8812 * x[11] ** 0.3424 - 1
        gx[6] = 0.0488 * x[8] * x[6] ** 1.893 * x[10] ** 0.316 - 1
        gx[7] = 0.0099 * x[0] / x[2] - 1
        gx[8] = 0.0193 * x[1] / x[3] - 1
        gx[9] = 0.0298 * x[0] / x[4] - 1
        gx[10] = 47.136 * x[1] ** 0.333 / x[9] * x[11] - 1.333 * x[7] * x[12] ** 2.1195 + 62.08 * x[12] ** 2.1195 * x[7] ** 0.2 / (x[11] * x[9]) - 1
        gx[11] = 0.056 * x[1] / x[5] - 1
        gx[12] = 2 / x[8] - 1
        gx[13] = 2 / x[9] - 1
        gx[14] = x[11] / x[10] - 1
        return gx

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
