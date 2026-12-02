#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``HeatExchangerNetworkDesignCase2Problem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class HeatExchangerNetworkDesignCase2Problem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x10, x11]
    Heat Exchanger Network Design (case 2).
    """

    name = "Heat Exchanger Network Design Case 2 (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(
            n_dims=11,
            n_objs=1,
            n_cons=9,
            n_eq_cons=9,
            bounds=np.array(
                [
                    (10**4, 81.9 * 10**4),
                    (10**4, 113.1 * 10**4),
                    (10**4, 205 * 10**4),
                    (0.0, 5.074 * 10 ** (-2)),
                    (0.0, 5.074 * 10 ** (-2)),
                    (0.0, 5.074 * 10 ** (-2)),
                    (100, 200.0),
                    (100.0, 300.0),
                    (100.0, 300),
                    (100.0, 300),
                    (100, 400.0),
                ]
            ),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (x[0] / (120 * x[3])) ** 0.6 + (x[1] / (80 * x[4])) ** 0.6 + (x[2] / (40 * x[5])) * 0.6
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] - 1e4 * (x[6] - 100)
        hx[1] = x[1] - 1e4 * (x[7] - x[6])
        hx[2] = x[2] - 1e4 * (500 - x[7])
        hx[3] = x[0] - 1e4 * (300 - x[8])
        hx[4] = x[1] - 1e4 * (400 - x[9])
        hx[5] = x[2] - 1e4 * (600 - x[10])
        hx[6] = x[3] * np.log(np.abs(x[8] - 100) + 1e-8) - x[3] * np.log(300 - x[6] + 1e-8) - x[8] - x[6] + 400
        hx[7] = x[4] * np.log(np.abs(x[9] - x[6]) + 1e-8) - x[4] * np.log(np.abs(400 - x[7]) + 1e-8) - x[9] + x[6] - x[7] + 400
        hx[8] = x[5] * np.log(np.abs(x[10] - x[7]) + 1e-8) - x[5] * np.log(100) - x[10] + x[7] + 100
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
