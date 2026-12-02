#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ProcessFlowSheetingProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class ProcessFlowSheetingProblem(EngineerBase):
    """
    Process design and synthesis problems.

    [x1, x2, x3]
    Process flow sheeting problem.
    """

    name = "Process flow sheeting problem (Process design and synthesis problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(n_dims=3, n_objs=1, n_cons=3, n_ineq_cons=3, bounds=np.array([(-2.22554, -1), (0.2, 1.0), (0.0, 1.99)]), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 5 * (x[0] - 0.5) ** 2 + 0.8 - 0.7 * x[2]
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[2] = int(x[2])
        return x

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        g1 = -np.exp(x[0] - 0.2) - x[1]
        g2 = x[1] + 1.1 * x[2] + 1
        g3 = x[0] - x[2] - 0.2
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
        if not isinstance(x[2], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
