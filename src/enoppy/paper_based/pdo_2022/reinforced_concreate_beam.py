#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``ReinforcedConcreateBeamProblem`` from ``pdo_2022``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer
from enoppy.utils.encoder import LabelEncoder


class ReinforcedConcreateBeamProblem(Engineer):
    """
    x = [x1, x2, x3] = [index of the steel area As, width b, depth h].

    Formulation of Amir & Hasegawa (1989) as reproduced by Prayogo et al., Civil Engineering Dimension
    19(1), 2017: f = 29.4 As + 0.6 b h. Their optimum (As=6.32, b=34, h=8.5) gives f = 359.208.
    """

    name = "Reinforced Concreate Beam Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=3, n_objs=1, n_cons=2, bounds=[(0.0, 10.99), (28.0, 40.99), (5.0, 10.0)], f_penalty=f_penalty)
        self.x0 = [6.0, 6.16, 6.32, 6.6, 7.0, 7.11, 7.2, 7.8, 7.9, 8.0, 8.4]
        self.le = LabelEncoder()
        self.le.fit(self.x0)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x = np.array(x, dtype=float)
        x[0] = self.le.inverse_transform([int(x[0])])[0]
        x[1] = int(x[1])
        return x

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 29.4 * x[0] + 0.6 * x[1] * x[2]
        return np.array([f1])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        g1 = x[1] / x[2] - 4
        g2 = 180 + 7.375 * x[0] ** 2 / x[2] - x[0] * x[1]
        return np.array([g1, g2])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        if not isinstance(x[0], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
