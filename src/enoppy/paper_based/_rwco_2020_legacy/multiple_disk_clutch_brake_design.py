#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``MultipleDiskClutchBrakeDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class MultipleDiskClutchBrakeDesignProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2, x3, x4, x5]
    Multiple disk clutch brake design problem.
    """

    name = "Multiple disk clutch brake design problem (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.Mf = 3
        self.Ms = 40
        self.Iz = 55
        self.n = 250
        self.Tmax = 15
        self.s = 1.5
        self.delta = 0.5
        self.Vsrmax = 10
        self.rho = 0.0000078
        self.pmax = 1
        self.mu = 0.6
        self.Lmax = 30
        self.delR = 20
        super().__init__(
            n_dims=5, n_objs=1, n_cons=8, n_ineq_cons=8, bounds=np.array([(60, 80.99), (90, 110.99), (1, 3.99), (0, 1000.99), (2, 9.99)]), epsilon=10 ** (-4), f_penalty=f_penalty
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = np.pi * (x[1] ** 2 - x[0] ** 2) * x[2] * (x[4] + 1) * self.rho
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        Rsr = 2 / 3 * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 * x[0] ** 2)
        Vsr = np.pi * Rsr * self.n / 30
        A = np.pi * (x[1] ** 2 - x[0] ** 2)
        Prz = x[3] / A
        w = np.pi * self.n / 30
        Mh = 2 / 3 * self.mu * x[3] * x[4] * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 - x[0] ** 2)
        T = self.Iz * w / (Mh + self.Mf)

        gx = np.zeros(self.n_ineq_cons)
        gx[0] = Prz - self.pmax
        gx[1] = Prz * Vsr - self.pmax * self.Vsrmax
        gx[2] = x[0] + self.delR - x[1]
        gx[3] = (x[4] + 1) * (x[2] + self.delta) - self.Lmax
        gx[4] = self.s * self.Ms - Mh
        gx[5] = -T
        gx[6] = Vsr - self.Vsrmax
        gx[7] = T - self.Tmax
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
