#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ProcessSynthesis02Problem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class ProcessSynthesis02Problem(EngineerBase):
    """
    Process design and synthesis problems.

    [x1, x2,..., x9]
    Process synthesis problem 02.
    """

    name = "Process synthesis 02 problem (Process design and synthesis problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        bounds = [
            (0.0, 100.0),
        ] * 3 + [
            (0.0, 1.99),
        ] * 4
        super().__init__(n_dims=7, n_objs=1, n_cons=9, n_ineq_cons=9, bounds=np.array(bounds), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (1 - x[3]) ** 2 + (1 - x[4]) ** 2 + (1 - x[5]) ** 2 - np.log(1 + x[6]) + (1 - x[0]) ** 2 + (2 - x[1]) ** 2 + (3 - x[2]) ** 2
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[3] = int(x[3])
        x[4] = int(x[4])
        x[5] = int(x[5])
        x[6] = int(x[6])
        return x

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        g1 = np.sum(x[:5]) - 5
        g2 = x[0] ** 2 + x[1] ** 2 + x[2] ** 2 + x[5] ** 3 - 5.5
        g3 = x[0] + x[3] - 1.2
        g4 = x[1] + x[4] - 1.8
        g5 = x[2] + x[5] - 2.5
        g6 = x[0] + x[6] - 1.2
        g7 = x[4] ** 2 + x[1] ** 2 - 1.64
        g8 = x[5] ** 2 + x[2] ** 2 - 4.25
        g9 = x[4] ** 2 + x[2] ** 2 - 4.64
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[3], int) or not isinstance(x[4], int) or not isinstance(x[5], int) or not isinstance(x[6], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
