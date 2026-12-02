#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PropaneIsobutaneNButaneNonsharpSeparationProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class PropaneIsobutaneNButaneNonsharpSeparationProblem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x47, x48]
    Propane, Isobutane, n-Butane Nonsharp Separation.
    """

    name = "Propane, Isobutane, n-Butane Nonsharp Separation (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        bounds = (
            [
                (0.0, 150),
            ]
            * 20
            + [
                (0.0, 1),
            ]
            * 3
            + [(0.85, 1), (0.0, 30), (0.85, 1), (0.0, 30), (0.85, 1), (0.0, 30), (0.0, 1), (0.85, 1), (0.0, 30), (0.0, 1), (0.0, 1), (0.0, 30), (0.0, 1), (0.0, 30)]
            + [
                (0.0, 1),
            ]
            * 11
        )
        self.c = np.array([[0.23947, 0.75835], [-0.0139904, -0.0661588], [0.0093514, 0.0338147], [0.0077308, 0.0373349], [-0.0005719, 0.0016371], [0.0042656, 0.0288996]])
        super().__init__(n_dims=48, n_objs=1, n_cons=38, n_eq_cons=38, bounds=np.array(bounds), epsilon=10 ** (-4), f_penalty=f_penalty)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = (
            self.c[0, 0]
            + (self.c[1, 0] + self.c[2, 0] * x[23] + self.c[3, 0] * x[27] + self.c[4, 0] * x[32] + self.c[5, 0] * x[33]) * x[4]
            + self.c[0, 1]
            + (self.c[1, 1] + self.c[2, 1] * x[25] + self.c[3, 1] * x[30] + self.c[4, 1] * x[37] + self.c[5, 1] * x[38]) * x[12]
        )
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + x[1] + x[2] + x[3] - 300
        hx[1] = x[5] - x[6] - x[7]
        hx[2] = x[8] - x[9] - x[10] - x[11]
        hx[3] = x[13] - x[14] - x[15] - x[16]
        hx[4] = x[17] - x[18] - x[19]
        hx[5] = x[5] * x[20] - x[23] * x[24]
        hx[6] = x[13] * x[21] - x[25] * x[26]
        hx[7] = x[8] * x[22] - x[27] * x[28]
        hx[8] = x[17] * x[29] - x[30] * x[31]
        hx[9] = x[24] - x[4] * x[32]
        hx[10] = x[28] - x[4] * x[33]
        hx[11] = x[34] - x[4] * x[35]
        hx[12] = x[36] - x[12] * x[37]
        hx[13] = x[26] - x[12] * x[38]
        hx[14] = x[31] - x[12] * x[39]
        hx[15] = x[24] - x[5] * x[20] - x[8] * x[40]
        hx[16] = x[28] - x[5] * x[41] - x[8] * x[22]
        hx[17] = x[34] - x[5] * x[42] - x[8] * x[43]
        hx[18] = x[36] - x[13] * x[44] - x[17] * x[45]
        hx[19] = x[26] - x[13] * x[21] - x[17] * x[46]
        hx[20] = x[31] - x[13] * x[47] - x[17] * x[29]
        hx[21] = 1 / 3 * x[0] + x[14] * x[44] - x[24]
        hx[22] = 1 / 3 * x[0] + x[14] * x[21] - x[28]
        hx[23] = 1 / 3 * x[0] + x[14] * x[47] - x[34]
        hx[24] = 1 / 3 * x[1] + x[9] * x[40] - x[36]
        hx[25] = 1 / 3 * x[1] + x[9] * x[22] - x[26]
        hx[26] = 1 / 3 * x[1] + x[9] * x[43] - x[31]
        hx[27] = 1 / 3 * x[2] + x[6] * x[20] + x[10] * x[40] + x[15] * x[44] + x[18] * x[45] - 30
        hx[28] = 1 / 3 * x[2] + x[6] * x[41] + x[10] * x[22] + x[15] * x[21] + x[18] * x[46] - 50
        hx[29] = 1 / 3 * x[2] + x[6] * x[42] + x[10] * x[43] + x[15] * x[47] + x[18] * x[29] - 30
        hx[30] = x[32] + x[33] + x[35] - 1
        hx[31] = x[20] + x[41] + x[42] - 1
        hx[32] = x[40] + x[22] + x[43] - 1
        hx[33] = x[37] + x[38] + x[39] - 1
        hx[34] = x[44] + x[21] + x[47] - 1
        hx[35] = x[45] + x[46] + x[29] - 1
        hx[36] = x[42]
        hx[37] = x[45]
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        hx_list = self.get_eq_cons(x)
        return np.array([np.abs(hval) - self.epsilon for hval in hx_list])

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
