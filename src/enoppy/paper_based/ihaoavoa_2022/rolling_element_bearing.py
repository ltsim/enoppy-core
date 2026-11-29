#!/usr/bin/env python
# Created by "Thieu" at 16:25, 09/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``RollingElementBearingProblem`` from ``ihaoavoa_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class RollingElementBearingProblem(Engineer):
    """x = [x1, x2, x3, x4, x5, x6, x7, x8, x9, x10] = [Dm, Db, Z, fi, f0, Kdmin, Kdmax, theta, e, C]."""

    name = "Rolling element bearing design problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(
            n_dims=10,
            n_objs=1,
            n_cons=9,
            bounds=[(125.0, 150.0), (10.5, 31.5), (4, 50), (0.515, 0.6), (0.515, 0.6), (0.4, 0.5), (0.6, 0.7), (0.3, 0.4), (0.02, 0.1), (0.6, 0.85)],
            f_penalty=f_penalty,
        )
        self.D = 160
        self.d = 90
        self.Bw = 30
        self.ri = self.ro = 11.033

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[2] = int(x[2])
        return x

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        gama = x[1] / x[0]
        t1 = 37.91 * (1 + (1.04 * ((1 - gama) / (1 + gama)) ** 1.72 * (x[3] / x[4] * (2 * x[4] - 1) / (2 * x[3] - 1)) ** 0.41) ** (10.0 / 3)) ** (-0.3)
        fc = t1 * (gama**0.3 * (1 - gama) ** 1.39 / ((1 + gama) ** (1.0 / 3))) * (2 * x[3] / (2 * x[3] - 1)) ** 0.41
        f1 = fc * x[2] ** (2.0 / 3) * x[1] ** 1.8 if x[1] <= 25.4 else 3.647 * fc * x[2] ** (2.0 / 3) * x[1] ** 1.4
        return np.array(
            [
                f1,
            ]
        )

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        T = self.D - self.d - 2 * x[1]
        xx = ((self.D - self.d) / 2 - 3 * (T / 4)) ** 2 + (self.D / 2 - T / 4 - x[1]) ** 2 - (self.d / 2 + T / 4) ** 2
        yy = 2 * ((self.D - self.d) / 2 - 3 * T / 4) * (self.D / 2 - T / 4 - x[1])
        theta0 = 2 * np.pi - 1.0 / np.cos(xx / yy)

        g1 = theta0 / (2.0 / np.sin(x[1] / x[0])) - x[2] + 1
        g2 = x[5] * (self.D - self.d) - 2 * x[1]
        g3 = 2 * x[1] - x[6] * (self.D - self.d)
        g4 = x[-1] * self.Bw - x[1]
        g5 = 0.5 * (self.D + self.d) - x[0]
        g6 = x[0] - (0.5 + x[-2]) * (self.D + self.d)
        g7 = x[-3] * x[1] - 0.5 * (self.D - x[0] - x[1])
        g8 = 0.515 - x[3]
        g9 = 0.515 - x[4]
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
