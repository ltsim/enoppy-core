#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``BlendingPoolingSeparationProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class BlendingPoolingSeparationProblem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x37, x38]
    Blending-Pooling-Separation problem.
    """

    name = "Blending-Pooling-Separation problem (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(
            n_dims=38,
            n_objs=1,
            n_cons=32,
            n_eq_cons=32,
            bounds=np.array(
                [
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 90),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 150),
                    (0.0, 90),
                    (0.0, 1),
                    (0.0, 1.2),
                    (0.0, 1),
                    (0.0, 1),
                    (0.0, 1),
                    (0.0, 0.5),
                    (0.0, 1),
                    (0.0, 1),
                    (0.0, 0.5),
                    (0.0, 0.5),
                    (0.0, 0.5),
                    (0.0, 1.2),
                    (0.0, 0.5),
                    (0.0, 1.2),
                    (0.0, 1.2),
                    (0.0, 0.5),
                    (0.0, 1.2),
                    (0.0, 1.2),
                ]
            ),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = 0.9979 + 0.00432 * x[4] + 0.01517 * x[12]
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
        hx[5] = x[4] * x[20] - x[5] * x[21] - x[8] * x[22]
        hx[6] = x[4] * x[23] - x[5] * x[24] - x[8] * x[25]
        hx[7] = x[4] * x[26] - x[5] * x[27] - x[8] * x[28]
        hx[8] = x[12] * x[29] - x[13] * x[30] - x[17] * x[31]
        hx[9] = x[12] * x[32] - x[13] * x[33] - x[17] * x[34]
        hx[10] = x[12] * x[35] - x[13] * x[36] - x[17] * x[36]
        hx[11] = 1 / 3 * x[0] + x[14] * x[30] - x[4] * x[20]
        hx[12] = 1 / 3 * x[0] + x[14] * x[33] - x[4] * x[23]
        hx[13] = 1 / 3 * x[0] + x[14] * x[36] - x[4] * x[26]
        hx[14] = 1 / 3 * x[1] + x[9] * x[22] - x[12] * x[29]
        hx[15] = 1 / 3 * x[1] + x[9] * x[25] - x[12] * x[32]
        hx[16] = 1 / 3 * x[1] + x[9] * x[28] - x[12] * x[35]
        hx[17] = 1 / 3 * x[2] + x[6] * x[21] + x[10] * x[22] + x[15] * x[30] + x[18] * x[31] - 30
        hx[18] = 1 / 3 * x[2] + x[6] * x[24] + x[10] * x[25] + x[15] * x[33] + x[18] * x[34] - 50
        hx[19] = 1 / 3 * x[2] + x[6] * x[27] + x[10] * x[28] + x[15] * x[36] + x[18] * x[37] - 30
        hx[20] = x[20] + x[23] + x[26] - 1
        hx[21] = x[21] + x[24] + x[27] - 1
        hx[22] = x[22] + x[25] + x[28] - 1
        hx[23] = x[29] + x[32] + x[35] - 1
        hx[24] = x[30] + x[33] + x[36] - 1
        hx[25] = x[31] + x[34] + x[37] - 1
        hx[26] = x[24]
        hx[27] = x[27]
        hx[28] = x[22]
        hx[29] = x[36]
        hx[30] = x[31]
        hx[31] = x[34]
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
