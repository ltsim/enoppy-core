#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``HeatExchangerNetworkDesignCase1Problem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class HeatExchangerNetworkDesignCase1Problem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x9]
    Heat Exchanger Network Design (case 1).
    """

    name = "Heat Exchanger Network Design Case 1 (Industrial Chemical Processes)"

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
            n_cons=8,
            n_eq_cons=8,
            bounds=np.array([(0.0, 10.0), (0.0, 200), (0.0, 100.0), (0.0, 200.0), (1000, 2000000), (0.0, 600.0), (100, 600.0), (100.0, 600.0), (100.0, 900)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 35 * x[0] ** 0.6 + 35 * x[1] ** 0.6
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        hx = np.zeros(self.n_eq_cons)
        hx[0] = 200 * x[0] * x[3] - x[2]
        hx[1] = 200 * x[1] * x[5] - x[4]
        hx[2] = x[2] - 10000 * (x[6] - 100)
        hx[3] = x[4] - 10000 * (300 - x[6])
        hx[4] = x[2] - 10000 * (600 - x[7])
        hx[5] = x[4] - 10000 * (900 - x[8])
        hx[6] = x[3] * np.log(x[7] - 100 + 1e-8) - x[3] * np.log((600 - x[6]) + 1e-8) - x[7] + x[6] + 500
        hx[7] = x[5] * np.log(x[8] - x[6] + 1e-8) - x[5] * np.log(600) - x[8] + x[6] + 600
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        hx_list = self.get_eq_cons(x)
        return np.array([np.abs(hval) - self.epsilon for hval in hx_list])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
