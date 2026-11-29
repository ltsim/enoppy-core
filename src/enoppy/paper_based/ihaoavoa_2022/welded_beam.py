#!/usr/bin/env python
# Created by "Thieu" at 16:25, 09/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``WeldedBeamProblem`` from ``ihaoavoa_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class WeldedBeamProblem(Engineer):
    """
    x = [x1, x2, x3, x4] = [h, l, t, b].

    Transcribed as printed in Xiao et al. 2022 (IHAOAVOA), section 5.2. The printed bending stress and
    deflection differ from the usual Coello form (E appears in the stress, so g2 is practically never
    active), as does the x2^2/4 term of J. Use ``pdo_2022.WeldedBeamProblem`` for the usual J.
    """

    name = "Welded beam design problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=7, bounds=[(0.1, 2.0), (0.1, 10.0), (0.1, 10.0), (0.1, 2.0)], f_penalty=f_penalty)
        self.L = 14
        self.E = 30 * 10**6
        self.G = 12 * 10**6
        self.theta_max = 0.25
        self.tau_max = 13600
        self.xichma_max = 30000
        self.P = 6000

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 1.10471 * x[0] ** 2 * x[1] + 0.04811 * x[2] * x[3] * (14 + x[1])
        return np.array(
            [
                f1,
            ]
        )

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        Pc = 4.013 * self.E * np.sqrt(x[2] ** 2 * x[3] ** 6 / 36) / self.L**2 * (1 - x[2] * np.sqrt(self.E / (4 * self.G)) / (2 * self.L))
        theta_z = 6 * self.P * self.L**3 / (self.E * x[2] ** 2 * x[3])
        xichma_z = 6 * self.P * self.L / (self.E * x[2] ** 2 * x[3])
        jj = 2 * np.sqrt(2) * x[0] * x[1] * (x[1] ** 2 / 4 + ((x[0] + x[2]) / 2) ** 2)
        R = np.sqrt(x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4)
        M = self.P * (self.L + x[1] / 2)
        tau2 = M * R / jj
        tau1 = self.P / (np.sqrt(2) * x[0] * x[1])
        tau = np.sqrt(tau1**2 + 2 * tau1 * tau2 * x[1] / (2 * R) + tau2**2)

        g1 = tau - self.tau_max
        g2 = xichma_z - self.xichma_max
        g3 = theta_z - self.theta_max
        g4 = x[0] - x[3]
        g5 = self.P - Pc
        g6 = 0.125 - x[0]
        g7 = 1.10471 * x[0] ** 2 + 0.04811 * x[2] * x[3] * (14 + x[1]) - 5
        return np.array([g1, g2, g3, g4, g5, g6, g7])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
