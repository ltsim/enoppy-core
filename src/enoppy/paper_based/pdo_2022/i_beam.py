#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``IBeamProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class IBeamProblem(Engineer):
    """
    Minimizes the vertical deflection of a beam.

        [x1, x2, x3, x4] = [b, h, t_w, t_f].
    """

    name = "I Beam Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=4, n_objs=1, n_cons=2, bounds=[(10, 50.0), (10, 80.0), (0.9, 5.0), (0.9, 5.0)], f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 500.0 / ((x[2] * (x[1] - 2 * x[3]) ** 3) / 12 + (x[0] * x[3] ** 3 / 6) + 2 * x[0] * x[3] * (x[1] - x[3]) ** 2)
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = 2 * x[0] * x[2] + x[2] * (x[1] - 2 * x[3]) - 300
        g2 = (
            (18 * x[1] * 10**4) / (x[2] * (x[1] - 2 * x[3]) ** 3 + 2 * x[0] * x[2] * (4 * x[3] ** 2 + 3 * x[1] * (x[1] - 2 * x[3])))
            + 15 * x[0] * 10**3 / ((x[1] - 2 * x[3]) * x[2] ** 2 + 2 * x[2] * x[0] ** 3)
            - 56
        )
        return np.array([g1, g2])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
