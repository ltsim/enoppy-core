#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``MultiProductBatchPlantProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class MultiProductBatchPlantProblem(Engineer):
    """
    x = [N1, N2, N3, V1, V2, V3, TL1, TL2, B1, B2] = [x1, x2, x3, x4, x5, x6, x7, x8, x9, x10].

    Ref: Kumar et al., CEC2021 real-world multi-objective suite (RWMOP), problem RCM19,
    Swarm Evol. Comput. 67:100961. N1..N3 are rounded half away from zero, as in its evaluator.
    Bounds and constraints also match the MOEOSMA authors' code (https://github.com/Shihong-Yin/MOEOSMA).
    """

    name = "Multi-product batch plant problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        self.N = 2
        self.M = 3
        self.alpha = np.array([250, 250, 250])
        self.beta = np.array([0.6, 0.6, 0.6])
        self.H = 6000
        self.Q = np.array([40000, 20000])
        self.S = np.array([[2, 3, 4], [4, 6, 3]])
        self.t = np.array([[8, 20, 8], [16, 4, 4]])
        super().__init__(
            n_dims=10, n_objs=3, n_cons=10, bounds=([(0.51, 3.49)] * self.M + [(250, 2500)] * self.M + [(6, 20), (4, 16), (40, 700), (10, 450)]), epsilon=1e-4, f_penalty=f_penalty
        )

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round the unit counts N1..N3 on a copy of the solution."""
        x = np.array(x, dtype=float)
        x[: self.M] = np.sign(x[: self.M]) * np.floor(np.abs(x[: self.M]) + 0.5)  # MATLAB round(): half away from zero
        return x

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        x = self.amend_position(x)
        f1 = np.sum(self.alpha * x[: self.M] * (x[self.M : 2 * self.M] ** self.beta))
        f2 = 65 * (self.Q[0] / x[8] + self.Q[1] / x[9]) + 0.08 * self.Q[0] + 0.1 * self.Q[1]
        f3 = self.Q[0] * x[6] / x[8] + self.Q[1] * x[7] / x[9]
        return np.array([f1, f2, f3])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        x = self.amend_position(x)
        units, volumes = x[: self.M], x[self.M : 2 * self.M]
        cycle_times, batches = x[2 * self.M : 2 * self.M + self.N], x[2 * self.M + self.N :]
        g1 = np.array([np.sum(self.Q * cycle_times / batches) - self.H])
        g2 = self.S.T @ batches - volumes
        g3 = (self.t - np.outer(cycle_times, units)).ravel()
        return np.concatenate([g1, g2, g3])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
