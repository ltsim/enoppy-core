#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ProcessDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class ProcessDesignProblem(EngineerBase):
    """
    Process design and synthesis problems.

    [x1, x2,..., x5]
    Process design Problem.
    """

    name = "Process design Problem (Process design and synthesis problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.a = [85.334407, 0.0056858, 0.0006262, 0.0022053, 80.51249, 0.0071317, 0.0029955, 0.0021813, 9.300961, 0.0047026, 0.0012547, 0.0019085]
        super().__init__(
            n_dims=5, n_objs=1, n_cons=3, n_ineq_cons=3, bounds=np.array([(27.0, 45), (27.0, 45), (27.0, 45), (78, 102.99), (33, 45.99)]), epsilon=10 ** (-4), f_penalty=f_penalty
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = -5.357854 * x[0] ** 2 + 0.835689 * x[3] * x[2] - 37.29329 * x[3] + 40792.141
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[3] = int(x[3])
        x[4] = int(x[4])
        return x

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        g1 = -92 + self.a[2] * x[3] * x[1] + self.a[0] + self.a[1] * x[3] * x[2] - self.a[3] * x[3] * x[2]
        g2 = -110 + self.a[6] * x[3] * x[1] + self.a[4] + self.a[5] * x[4] * x[2] + self.a[7] * x[0] ** 2
        g3 = self.a[8] + self.a[10] * x[3] * x[0] + self.a[9] * x[3] * x[2] - 25 + self.a[11] * x[0] * x[1]
        return np.array([g1, g2, g3])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[3], int) or not isinstance(x[4], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
