#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``TensionCompressionSpringDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class TensionCompressionSpringDesignProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2, x3]
    Tension/compression spring design.
    """

    name = "Tension/compression spring design (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(n_dims=3, n_objs=1, n_cons=4, n_ineq_cons=4, bounds=np.array([(0.05, 2.0), (0.25, 1.3), (2.0, 15.0)]), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = x[0] ** 2 * x[1] * (x[2] + 2)
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 1 - (x[1] ** 3 * x[2]) / (71785 * x[0] ** 4)
        gx[1] = (4 * x[1] ** 2 - x[0] * x[1]) / (12566 * (x[1] * x[0] ** 3 - x[0] ** 4)) + 1 / (5108 * x[0] ** 2) - 1
        gx[2] = 1 - 140.45 * x[0] / (x[1] ** 2 * x[2])
        gx[3] = (x[0] + x[1]) / 1.5 - 1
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
