#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PressureVesselDesignProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class PressureVesselDesignProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2, x3, x4]
    Pressure vessel design.
    """

    name = "Pressure vessel design (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=4, n_ineq_cons=4, bounds=np.array([(1, 99.99), (1, 99.99), (10.0, 200), (10.0, 200)]), epsilon=10 ** (-4), f_penalty=f_penalty)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[0] = int(x[0])
        x[1] = int(x[1])
        return x

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        z1 = 0.0625 * x[0]
        z2 = 0.0625 * x[1]
        f1 = 0.6224 * z1 * x[2] * x[3] + 1.7781 * z2 * x[2] ** 2 + 3.1661 * z1**2 * x[3] + 19.84 * z1**2 * x[2]
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        z1 = 0.0625 * x[0]
        z2 = 0.0625 * x[1]
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 0.00954 * x[2] - z2
        gx[1] = 0.0193 * x[2] - z1
        gx[2] = x[3] - 240
        gx[3] = 1296000 - np.pi * x[2] ** 2 * x[3] - 4 / 3 * np.pi * x[2] ** 3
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
        if not isinstance(x[0], int) or not isinstance(x[1], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
