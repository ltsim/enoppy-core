#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``VibratingPlatformProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class VibratingPlatformProblem(Engineer):
    """
    x = [d1, d2, d3, b, L] = [x0, x1, x2, x3, x4].

    Original Ref: On improving multiobjective genetic algorithms for design optimization

    Layer constants and f1 = -pi / (2 L^2) sqrt(|EI / mu|) follow the MOEOSMA authors' code
    (https://github.com/Shihong-Yin/MOEOSMA).
    """

    name = "Vibrating platform design problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=5, n_objs=2, n_cons=5, bounds=[(0.05, 0.5), (0.2, 0.5), (0.2, 0.6), (0.35, 0.5), (3, 6)], f_penalty=f_penalty)
        self.E1 = 1.6
        self.E2 = 70
        self.E3 = 200
        self.rho1 = 100
        self.rho2 = 2770
        self.rho3 = 7780
        self.c1 = 500
        self.c2 = 1500
        self.c3 = 800

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        d1, d2, d3, b, L = x
        EI = (2 * b / 3) * (self.E1 * d1**3 - self.E2 * (d1**3 - d2**3) - self.E3 * (d2**3 - d3**3))
        mu = 2 * b * (self.rho1 * d1 - self.rho2 * (d1 - d2) - self.rho3 * (d2 - d3))
        f1 = -np.pi / (2 * L**2) * np.sqrt(np.abs(EI / mu))
        f2 = 2 * b * L * (self.c1 * d1 - self.c2 * (d1 - d2) - self.c3 * (d2 - d3))
        return np.array([f1, f2])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        d1, d2, d3, b, L = x
        mu = 2 * b * (self.rho1 * d1 - self.rho2 * (d1 - d2) - self.rho3 * (d2 - d3))
        g1 = mu * L - 2800
        g2 = d1 - d2
        g3 = d2 - d1 - 0.15
        g4 = d2 - d3
        g5 = d3 - d2 - 0.01
        return np.array([g1, g2, g3, g4, g5])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
