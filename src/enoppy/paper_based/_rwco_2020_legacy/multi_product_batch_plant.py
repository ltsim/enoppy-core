#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``MultiProductBatchPlantProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class MultiProductBatchPlantProblem(EngineerBase):
    """
    Process design and synthesis problems.

    [x1, x2,..., x10]
    Multi-product batch plant.
    """

    name = "Multi-product batch plant (Process design and synthesis problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.S = np.array([[2, 3, 4], [4, 6, 3]])
        self.t = np.array([[8, 20, 8], [16, 4, 4]])
        self.H = 6000
        self.alp = 250
        self.beta = 0.6
        self.Q1 = 40000
        self.Q2 = 20000
        super().__init__(
            n_dims=10,
            n_objs=1,
            n_cons=13,
            n_ineq_cons=13,
            bounds=np.array([(1, 3.99), (1, 3.99), (1, 3.99), (250, 2500), (250, 2500), (250, 2500), (20 / 3, 20), (16 / 3, 16), (40, 700), (10, 450)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        N1, N2, N3, V1, V2, V3, _TL1, _TL2, _B1, _B2 = x
        f1 = self.alp * (N1 * V1**self.beta + N2 * V2**self.beta + N3 * V3**self.beta)
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        x[0] = int(x[0])
        x[1] = int(x[1])
        x[2] = int(x[2])
        return x

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        N1, N2, N3, V1, V2, V3, TL1, TL2, B1, B2 = x
        g1 = self.S[0, 0] * B1 - V1
        g2 = self.S[0, 1] * B1 - V2
        g3 = self.S[0, 2] * B1 - V3
        g4 = self.S[1, 0] * B2 - V1
        g5 = self.S[1, 1] * B2 - V2
        g6 = self.S[1, 2] * B2 - V3
        g7 = self.Q1 * TL1 / B1 + self.Q2 * TL2 / B2 - self.H
        g8 = self.t[0, 0] - N1 * TL1
        g9 = self.t[0, 1] - N2 * TL1
        g10 = self.t[0, 2] - N3 * TL1
        g11 = self.t[1, 0] - N1 * TL2
        g12 = self.t[1, 1] - N2 * TL2
        g13 = self.t[1, 2] - N3 * TL2
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[0], int) or not isinstance(x[1], int) or not isinstance(x[2], int):
            x = self.amend_position(x, self.lb, self.ub)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
