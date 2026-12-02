#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``RobotGripperProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase

_GRIPPER_BOUNDS = np.array([(0, 60.0), (0, 60.0), (0, 90.0), (0, 90.0), (0, 90.0)])


class RobotGripperProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2, x3, x4, x5]
    Robot gripper problem.
    """

    name = "Robot gripper problem (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.N = 350
        self.N1 = 750
        self.N2 = 450
        self.N3 = 250
        self.N4 = 150
        self.rho = 7200
        self.a = 3
        self.mu = 0.35
        self.s = 1.75 * 1e6
        self.t = 8 * 1e-3
        super().__init__(
            n_dims=len(_GRIPPER_BOUNDS),  # the frozen module declared 7 dims against 5 bounds; keep them consistent
            n_objs=1,
            n_cons=11,
            n_eq_cons=3,
            n_ineq_cons=8,
            bounds=_GRIPPER_BOUNDS,
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        d1 = x[0] * 1e-3
        d2 = x[1] * 1e-3
        d3 = x[2] * 1e-3
        d4 = x[3] * 1e-3
        w = x[4] * 1e-3
        f1 = (
            self.rho
            * w
            * np.pi
            / 4
            * (d1**2 * (1 + (self.N1 / self.N) ** 2) + d2**2 * (1 + (self.N2 / self.N) ** 2) + d3**2 * (1 + (self.N3 / self.N) ** 2) + d4**2 * (1 + (self.N4 / self.N) ** 2))
        )
        return np.array(
            [
                f1,
            ]
        )

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        d1 = x[0] * 1e-3
        d2 = x[1] * 1e-3
        d3 = x[2] * 1e-3
        d4 = x[3] * 1e-3
        C1 = np.pi * d1 / 2 * (1 + self.N1 / self.N) + (self.N1 / self.N - 1) ** 2 * d1**2 / (4 * self.a) + 2 * self.a
        C2 = np.pi * d2 / 2 * (1 + self.N2 / self.N) + (self.N2 / self.N - 1) ** 2 * d2**2 / (4 * self.a) + 2 * self.a
        C3 = np.pi * d3 / 2 * (1 + self.N3 / self.N) + (self.N3 / self.N - 1) ** 2 * d3**2 / (4 * self.a) + 2 * self.a
        C4 = np.pi * d4 / 2 * (1 + self.N4 / self.N) + (self.N4 / self.N - 1) ** 2 * d4**2 / (4 * self.a) + 2 * self.a
        hx = np.zeros(self.n_eq_cons)
        hx[0] = C1 - C2
        hx[1] = C1 - C3
        hx[2] = C1 - C4
        return np.array(
            [
                hx,
            ]
        )

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        d1 = x[0] * 1e-3
        d2 = x[1] * 1e-3
        d3 = x[2] * 1e-3
        d4 = x[3] * 1e-3
        w = x[4] * 1e-3
        R1 = np.exp(self.mu * (np.pi - 2 * np.arcsin((self.N1 / self.N - 1) * d1 / (2 * self.a))))
        R2 = np.exp(self.mu * (np.pi - 2 * np.arcsin((self.N2 / self.N - 1) * d2 / (2 * self.a))))
        R3 = np.exp(self.mu * (np.pi - 2 * np.arcsin((self.N3 / self.N - 1) * d3 / (2 * self.a))))
        R4 = np.exp(self.mu * (np.pi - 2 * np.arcsin((self.N4 / self.N - 1) * d4 / (2 * self.a))))
        P1 = self.s * self.t * w * (1 - np.exp(-self.mu * (np.pi - 2 * np.arcsin((self.N1 / self.N - 1) * d1 / (2 * self.a))))) * np.pi * d1 * self.N1 / 60
        P2 = self.s * self.t * w * (1 - np.exp(-self.mu * (np.pi - 2 * np.arcsin((self.N2 / self.N - 1) * d2 / (2 * self.a))))) * np.pi * d2 * self.N2 / 60
        P3 = self.s * self.t * w * (1 - np.exp(-self.mu * (np.pi - 2 * np.arcsin((self.N3 / self.N - 1) * d3 / (2 * self.a))))) * np.pi * d3 * self.N3 / 60
        P4 = self.s * self.t * w * (1 - np.exp(-self.mu * (np.pi - 2 * np.arcsin((self.N4 / self.N - 1) * d4 / (2 * self.a))))) * np.pi * d4 * self.N4 / 60
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = -R1 + 2
        gx[1] = -R2 + 2
        gx[2] = -R3 + 2
        gx[3] = -R4 + 2
        gx[4] = -P1 + (0.75 * 745.6998)
        gx[5] = -P2 + (0.75 * 745.6998)
        gx[6] = -P3 + (0.75 * 745.6998)
        gx[7] = -P4 + (0.75 * 745.6998)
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
