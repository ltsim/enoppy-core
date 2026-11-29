#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``BulkCarriersProblem`` from ``moeosma_2023``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import Engineer


class BulkCarriersProblem(Engineer):
    """
    x = [L, B, D, T, Vk, CB] = [x1, x2, x3, x4, x5, x6].

    Original Ref:
    """

    name = "Bulk carriers design problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
    ) -> None:
        super().__init__(n_dims=6, n_objs=3, n_cons=9, bounds=[(150, 274.32), (20, 32.31), (13, 25), (10, 11.71), (14.0, 18.0), (0.63, 0.75)], f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        L, B, D, T, Vk, CB = x
        # Calculate intermediate variables
        Sd = 5000 * Vk / 24
        Ws = 0.034 * L**1.7 * B**0.7 * D**0.4 * CB**0.5
        Wo = L**0.8 * B**0.6 * D**0.3 * CB**0.1
        a = 4456.51 - 8105.61 * CB + 4977.06 * CB**2
        b = -6960.32 + 12817 * CB - 10847.2 * CB**2
        Fn = 0.5144 * Vk / (9.8065 * L) ** 0.5
        P = (1.025 * L * B * T * CB) ** (2.0 / 3) * Vk**3 / (a + b * Fn)
        Wm = 0.17 * P**0.9
        Wls = Ws + Wo + Wm
        Dwt = 1.025 * L * B * T * CB - Wls
        Dc = 0.19 * 24 * P / 1000 + 0.2
        Dcwt = Dwt - Dc * (Sd + 5) - 2 * Dwt**0.5
        Rtpa = 350 / (Sd + 2 * Dcwt / 8000 + 2 * 0.5)
        Ca = Dcwt * Rtpa
        Cv = Rtpa * (105 * Dc * Sd + 6.3 * Dwt**0.8)
        Cr = 40000 * Dwt**0.3
        Cc = 2.6 * (2000 * Ws**0.85 + 3500 * Wo + 2400 * P**0.8)
        # Calculate objective functions
        f1 = (Cc + Cr + Cv) / Ca
        f2 = Wls
        f3 = -Ca
        return np.array([f1, f2, f3])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        L, B, D, T, Vk, CB = x
        Ws = 0.034 * L**1.7 * B**0.7 * D**0.4 * CB**0.5
        Wo = L**0.8 * B**0.6 * D**0.3 * CB**0.1
        a = 4456.51 - 8105.61 * CB + 4977.06 * CB**2
        b = -6960.32 + 12817 * CB - 10847.2 * CB**2
        Fn = 0.5144 * Vk / (9.8065 * L) ** 0.5
        P = (1.025 * L * B * T * CB) ** (2.0 / 3) * Vk**3 / (a + b * Fn)
        Wm = 0.17 * P**0.9
        Wls = Ws + Wo + Wm
        Dwt = 1.025 * L * B * T * CB - Wls
        g1 = -L / B + 6
        g2 = L / D - 15
        g3 = -L / T - 19
        g4 = T - 0.45 * Dwt**0.31
        g5 = T - 0.7 * D - 0.7
        g6 = Fn - 0.32
        g7 = -0.53 * T - ((0.085 * CB - 0.002) * B**2) / (T * CB) + (1 + 0.52 * D) + 0.07 * B
        g8 = -Dwt + 3000
        g9 = Dwt - 500000
        return np.array([g1, g2, g3, g4, g5, g6, g7, g8, g9])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.n_fe += 1
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
