#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``WeldedBeamDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class WeldedBeamDesignProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2, x3, x4]
    Welded beam design.
    """

    name = "Welded beam design (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.P = 6000
        self.L = 14
        self.delta_max = 0.25
        self.E = 30 * 1e6
        self.G = 12 * 1e6
        self.T_max = 13600
        self.sigma_max = 30000
        super().__init__(n_dims=4, n_objs=1, n_cons=5, n_ineq_cons=5, bounds=np.array([(0.125, 2), (0.1, 10), (0.1, 10), (0.1, 2)]), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 1.10471 * x[0] ** 2 * x[1] + 0.04811 * x[2] * x[3] * (14 + x[1])
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        Pc = 4.013 * self.E * np.sqrt(x[2] ** 2 * x[3] ** 6 / 30) / self.L**2 * (1 - x[2] / (2 * self.L) * np.sqrt(self.E / (4 * self.G)))
        sigma = 6 * self.P * self.L / (x[3] * x[2] ** 2)
        delta = 6 * self.P * self.L**3 / (self.E * x[2] ** 2 * x[3])
        J = 2 * (np.sqrt(2) * x[0] * x[1] * (x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4))
        R = np.sqrt(x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4)
        M = self.P * (self.L + x[1] / 2)
        ttt = M * R / J
        tt = self.P / (np.sqrt(2) * x[0] * x[1])
        t = np.sqrt(tt**2 + 2 * tt * ttt * x[1] / (2 * R) + ttt**2)
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = t - self.T_max
        gx[1] = sigma - self.sigma_max
        gx[2] = x[0] - x[3]
        gx[3] = delta - self.delta_max
        gx[4] = self.P - Pc
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
