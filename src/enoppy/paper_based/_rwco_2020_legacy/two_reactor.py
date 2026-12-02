#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``TwoReactorProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class TwoReactorProblem(EngineerBase):
    """
    Process design and synthesis problems.

    [x1, x2, ..., x8]
    Two-reactor problem.
    """

    name = "Two-reactor problem (Process design and synthesis problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        bounds = [
            (0.0, 100.0),
        ] * 6 + [
            (0.0, 1.99),
        ] * 2
        super().__init__(n_dims=8, n_objs=1, n_cons=9, n_eq_cons=5, n_ineq_cons=4, bounds=np.array(bounds), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 7.5 * x[6] + 5.5 * x[7] + 7 * x[4] + 6 * x[5] + 5 * (x[0] + x[1])
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[-1] = int(x[-1])
        x[-2] = int(x[-2])
        return x

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        h1 = x[6] + x[7] - 1
        h2 = x[2] - 0.9 * (1 - np.exp(0.5 * x[4])) * x[0]
        h3 = x[3] - 0.8 * (1 - np.exp(0.4 * x[5])) * x[1]
        h4 = x[2] + x[3] - 10
        h5 = x[2] * x[6] + x[3] * x[7] - 10
        return np.array([h1, h2, h3, h4, h5])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        g1 = x[4] - 10 * x[6]
        g2 = x[5] - 10 * x[7]
        g3 = x[0] - 20 * x[6]
        g4 = x[1] - 20 * x[7]
        return np.array([g1, g2, g3, g4])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        hx_list = self.get_eq_cons(x)
        hx_values = np.array([np.abs(hval) - self.epsilon for hval in hx_list])
        gx_values = self.get_ineq_cons(x)
        return np.concatenate((hx_values, gx_values))

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[-1], int) or not isinstance(x[-2], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
