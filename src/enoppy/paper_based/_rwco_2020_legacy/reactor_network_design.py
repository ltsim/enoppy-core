#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ReactorNetworkDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class ReactorNetworkDesignProblem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x6]
    Reactor Network Design Problem.
    """

    name = "Reactor Network Design (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.k1 = 0.09755988
        self.k2 = 0.99 * self.k1
        self.k3 = 0.0391908
        self.k4 = 0.9 * self.k3
        super().__init__(
            n_dims=6,
            n_objs=1,
            n_cons=5,
            n_eq_cons=4,
            n_ineq_cons=1,
            bounds=np.array([(0.0, 1), (0.0, 1), (0.0, 1), (0.0, 1), (1e-05, 16), (1e-05, 16)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = -x[3]
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + self.k1 * x[1] * x[4] - 1
        hx[1] = x[1] - x[0] + self.k2 * x[1] * x[5]
        hx[2] = x[2] + x[0] + self.k3 * x[2] * x[4] - 1
        hx[3] = x[3] - x[2] + x[1] - x[0] + self.k4 * x[3] * x[5]
        return hx

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        gx = x[4] ** 0.5 + x[5] ** 0.5 - 4
        return np.array(
            [
                gx,
            ]
        )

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
