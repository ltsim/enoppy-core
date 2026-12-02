#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``OptimalOperationAlkylationUnitProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class OptimalOperationAlkylationUnitProblem(EngineerBase):
    """
    Industrial Chemical Processes.

    [x1, x2, x3, x4,..., x7]
    Optimal Operation of Alkylation Unit.
    """

    name = "Optimal Operation of Alkylation Unit (Industrial Chemical Processes)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        super().__init__(
            n_dims=7,
            n_objs=1,
            n_cons=14,
            n_ineq_cons=14,
            bounds=np.array([(1000.0, 2000), (0.0, 100), (2000, 4000.0), (0.0, 100), (0.0, 100), (0.0, 20), (0, 200.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        f1 = -1.715 * x[0] - 0.035 * x[0] * x[5] - 4.0565 * x[2] - 10.0 * x[1] + 0.063 * x[2] * x[4]
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 0.0059553571 * x[5] ** 2 * x[0] + 0.88392857 * x[2] - 0.1175625 * x[5] * x[0] - x[0]
        gx[1] = 1.1088 * x[0] + 0.1303533 * x[0] * x[5] - 0.0066033 * x[0] * x[5] ** 2 - x[2]
        gx[2] = 6.66173269 * x[5] ** 2 + 172.39878 * x[4] - 56.596669 * x[3] - 191.20592 * x[5] - 10000
        gx[3] = 1.08702 * x[5] + 0.32175 * x[3] - 0.03762 * x[5] ** 2 - x[4] + 56.85075
        gx[4] = 0.006198 * x[6] * x[3] * x[2] + 2462.3121 * x[1] - 25.125634 * x[1] * x[3] - x[2] * x[3]
        gx[5] = 161.18996 * x[2] * x[3] + 5000.0 * x[1] * x[3] - 489510.0 * x[1] - x[2] * x[3] * x[6]
        gx[6] = 0.33 * x[6] - x[4] + 44.333333
        gx[7] = 0.022556 * x[4] - 0.007595 * x[6] - 1.0
        gx[8] = 0.00061 * x[2] - 0.0005 * x[0] - 1.0
        gx[9] = 0.819672 * x[0] - x[2] + 0.819672
        gx[10] = 24500.0 * x[1] - 250.0 * x[1] * x[3] - x[2] * x[3]
        gx[11] = 1020.4082 * x[3] * x[1] + 1.2244898 * x[2] * x[3] - 100000 * x[1]
        gx[12] = 6.25 * x[0] * x[5] + 6.25 * x[0] - 7.625 * x[2] - 100000
        gx[13] = 1.22 * x[2] - x[5] * x[0] - x[0] + 1.0
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        return self.get_ineq_cons(x)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
