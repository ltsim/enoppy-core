#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PistonLeverProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class PistonLeverProblem(Engineer):
    """[x1, x2, x3, x4] = [H, B, D, X]."""

    name = "Piston Lever Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=4, bounds=[(0.05, 500), (0.05, 500.0), (0.05, 120.0), (0.05, 500.0)], f_penalty=f_penalty)
        self.L = 240
        self.M_max = 1.8 * 10**6
        self.P = 1500
        self.Q = 10000
        self.theta = np.pi / 4

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        L1 = np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        L2 = np.sqrt((x[3] * np.sin(self.theta) + x[0]) ** 2 + (x[1] - x[3] * np.cos(self.theta)) ** 2)
        f1 = 0.25 * np.pi * x[2] ** 2 * (L2 - L1)
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        L1 = np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        L2 = np.sqrt((x[3] * np.sin(self.theta) + x[0]) ** 2 + (x[1] - x[3] * np.cos(self.theta)) ** 2)
        R = np.abs(-x[3] * (x[3] * np.sin(self.theta) + x[0]) + x[0] * (x[1] - x[3] * np.cos(self.theta))) / np.sqrt((x[3] - x[1]) ** 2 + x[0] ** 2)
        F = np.pi * self.P * x[2] ** 2 / 4
        g1 = self.Q * self.L * np.cos(self.theta) - R * F
        g2 = self.Q * (self.L - x[3]) - self.M_max
        g3 = 1.2 * (L2 - L1) - L1
        g4 = x[2] / 2 - x[1]
        return np.array([g1, g2, g3, g4])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
