#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``HaverlyPoolingProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class HaverlyPoolingProblem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x9]
    Haverly's Pooling Problem.
    """

    name = "Haverly's Pooling Problem (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(
            n_dims=9,
            n_objs=1,
            n_cons=6,
            n_eq_cons=4,
            n_ineq_cons=2,
            bounds=np.array([(0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 200.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Maximum to minimum by using negative sign."""
        f1 = -(9 * x[0] + 15 * x[1] - 6 * x[2] - 16 * x[3] - 10 * (x[4] + x[5]))
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[6] + x[7] - x[2] - x[3]
        hx[1] = x[0] - x[6] - x[4]
        hx[2] = x[1] - x[7] - x[5]
        hx[3] = x[8] * x[6] + x[8] * x[7] - 3 * x[2] - x[3]
        return hx

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[8] * x[6] + 2 * x[4] - 2.5 * x[0]
        gx[1] = x[8] * x[7] + 2 * x[5] - 1.5 * x[1]
        return gx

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
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
