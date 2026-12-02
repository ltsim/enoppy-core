#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``SpringProblem`` from ``moeosma_2023``."""

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define


@define(name="Spring Design Problem", bounds=((0, 41.99), (1.0, 30.0), (1, 32)), n_dims=3, n_objs=2, n_cons=8)
class SpringProblem(EngineerProblem):
    """
    x = [x1, x2, x3] = [d, D, N].

    The spring index is C = D / d, and the constraints follow the MOEOSMA authors' code
    (https://github.com/Shihong-Yin/MOEOSMA).

    The wire list keeps the entry 0.0105 as that code has it, although the standard wire gauge
    table suggests 0.105. The indices below refer to this list sorted ascending, which is why it is kept in wire-gauge order
    rather than numerical order.
    """

    #: Standard wire diameters, sorted ascending; the first decision variable indexes this.
    WIRE: Final[tuple[float, ...]] = tuple(
        sorted(
            (
                0.009,
                0.0095,
                0.0104,
                0.0118,
                0.0128,
                0.0132,
                0.014,
                0.015,
                0.0162,
                0.0173,
                0.018,
                0.02,
                0.023,
                0.025,
                0.028,
                0.032,
                0.035,
                0.041,
                0.047,
                0.054,
                0.063,
                0.072,
                0.08,
                0.092,
                0.0105,
                0.12,
                0.135,
                0.148,
                0.162,
                0.177,
                0.192,
                0.207,
                0.225,
                0.244,
                0.263,
                0.283,
                0.307,
                0.331,
                0.362,
                0.394,
                0.4375,
                0.5,
            )
        )
    )

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x = np.array(x, dtype=float)
        x[0] = self.WIRE[int(x[0])]
        x[2] = int(x[2])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        d, D, N = x
        C = D / d
        cf = (4 * C - 1) / (4 * C - 4) + 0.615 / C
        f1 = 0.25 * np.pi**2 * (d**2) * D * (N + 2)
        f2 = 8000 * cf * D / (np.pi * d**3)
        return np.array([f1, f2])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        G = 11.5 * 10**6
        K = G * (x[0] ** 4) / (8 * x[2] * (x[1] ** 3))
        lf = 1.05 * x[0] * (x[2] + 2) + 1000 / K
        C = x[1] / x[0]
        cf = (4 * C - 1) / (4 * C - 4) + 0.615 / C
        f2 = 8000 * cf * x[1] / (np.pi * x[0] ** 3)
        g1 = 0.25 * np.pi**2 * x[0] ** 2 * x[1] * (x[2] + 2) - 30
        g2 = f2 - 189000
        g3 = lf - 14
        g4 = 0.2 - x[0]
        g5 = x[0] + x[1] - 3
        g6 = 3 - C
        g7 = 300 / K - 6
        g8 = 1.25 - 700 / K
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[0], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.objectives(x)
        list_cons = self.constraints(x)
        return self.f_penalty(list_objs, list_cons)
