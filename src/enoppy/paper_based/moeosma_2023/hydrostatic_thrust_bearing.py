#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``HydrostaticThrustBearingProblem`` from ``moeosma_2023``."""

from collections.abc import Callable

import numpy as np

from enoppy.engineer import Engineer


class HydrostaticThrustBearingProblem(Engineer):
    """x = [x1, x2, x3, x4] = [R, R0, mu, Q]."""

    name = "Hydrostatic thrust bearing design problem"

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        super().__init__()
        self._n_dims = 4
        self._n_objs = 2
        self._n_cons = 7
        self.gamma = 0.0307
        self.g = 386.4
        self.N = 750
        self.Ws = 101000
        self.Pmax = 1000
        self.DeltaTmax = 50
        self.hmin = 0.001
        self.C = 0.5
        self.C1 = 10.04
        self.n = -3.55
        self._bounds = [(1.0, 16.0), (1.0, 16.0), (1e-6, 16e-6), (1.0, 16.0)]
        self.check_penalty_func(f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        R, R0, mu, Q = x
        P0 = 6 * mu * Q
        P = (np.log10(np.log10(8.122 * 10**6 * mu + 0.8)) - self.C1) / self.n
        DeltaT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.gamma * self.C * DeltaT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 - R0**4) / 4
        f1 = 1.0 / 12 * (Q * P0 / 0.7 + Ef)
        f2 = self.gamma / (self.g * P0) * (Q / (2 * np.pi * R * h))
        return np.array([f1, f2])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        R, R0, mu, Q = x
        P0 = 6 * mu * Q * np.log(R / R0)
        W = np.pi * P0 / 2
        P = (np.log10(np.log10(8.122 * 10**6 * mu + 0.8)) - self.C1) / self.n
        DeltaT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.gamma * self.C * DeltaT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 - R0**4) / 4
        g1 = self.Ws - W
        g2 = P0 - self.Pmax
        g3 = DeltaT - self.DeltaTmax
        g4 = self.hmin - h
        g5 = R0 - R
        g6 = self.gamma / (self.g * P0) * (Q / (2 * np.pi * R * h)) - 0.001
        g7 = W / (np.pi * (R**2 - R0**2)) - 5000
        return np.array([g1, g2, g3, g4, g5, g6, g7])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
