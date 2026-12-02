#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""``PlanetaryGearTrainDesignOptimizationProblem`` from ``_rwco_2020_legacy``."""

from collections.abc import Callable, Sequence

import numpy as np

from enoppy.engineer import EngineerBase


class PlanetaryGearTrainDesignOptimizationProblem(EngineerBase):
    """
    Mechanical design problems.

    [x1, x2,...,x9]
    Planetary gear train design optimization problem.
    """

    name = "Planetary gear train design optimization problem (Mechanical design problems)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        self.mind = [1.75, 2, 2.25, 2.5, 2.75, 3.0]
        self.Dmax = 220
        self.dlt22 = 0.5
        self.dlt33 = 0.5
        self.dlt55 = 0.5
        self.dlt35 = 0.5
        self.dlt34 = 0.5
        self.dlt56 = 0.5
        super().__init__(
            n_dims=9,
            n_objs=1,
            n_cons=11,
            n_eq_cons=1,
            n_ineq_cons=10,
            bounds=np.array([(17, 96.99), (14, 54.99), (14, 51.99), (17, 46.99), (14, 51.99), (48, 124.99), (3, 5.99), (0, 5.99), (0, 5.99)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Amend the candidate solution so it satisfies the problem's constraints."""
        return np.array(x, dtype=int)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function values for the candidate solution."""
        N1, N2, N3, N4, _N5, N6, _p = x[:6]
        i1 = N6 / N4
        i01 = 3.11
        i2 = N6 * (N1 * N3 + N2 * N4) / (N1 * N3 * (N6 - N4))
        i02 = 1.84
        iR = -(N2 * N6 / (N1 * N3))
        i0R = -3.11
        f1 = max([i1 - i01, i2 - i02, iR - i0R])
        return np.array([f1])

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_objs."""
        return self.get_objs(x)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint function values for the candidate solution."""
        _N1, _N2, _N3, N4, _N5, N6, p = x[:6]
        hx = np.remainder(N6 - N4, p)
        return np.array(
            [
                hx,
            ]
        )

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint function values for the candidate solution."""
        N1, N2, N3, N4, N5, N6, p = x[:6]
        m1 = self.mind[x[7]]
        m2 = self.mind[x[8]]
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = m2 * (N6 + 2.5) - self.Dmax
        gx[1] = m1 * (N1 + N2) + m1 * (N2 + 2) - self.Dmax
        gx[2] = m2 * (N4 + N5) + m2 * (N5 + 2) - self.Dmax
        gx[3] = np.abs(m1 * (N1 + N2) - m2 * (N6 - N3)) - m1 - m2
        gx[4] = -((N1 + N2) * np.sin(np.pi / p) - N2 - 2 - self.dlt22)
        gx[5] = -((N6 - N3) * np.sin(np.pi / p) - N3 - 2 - self.dlt33)
        gx[6] = -((N4 + N5) * np.sin(np.pi / p) - N5 - 2 - self.dlt55)
        beta = np.arccos(((N6 - N3) ** 2 + (N4 + N5) ** 2 - (N3 + N5) ** 2) / (2 * (N6 - N3) * (N4 + N5)))
        if beta == beta.real:
            gx[7] = (N3 + N5 + 2 + self.dlt35) ** 2 - ((N6 - N3) ** 2 + (N4 + N5) ** 2 - 2 * (N6 - N3) * (N4 + N5) * np.cos(2 * np.pi / p - beta))
        else:
            gx[7] = 1e6
        gx[8] = -(N6 - 2 * N3 - N4 - 4 - 2 * self.dlt34)
        gx[9] = -(N6 - N4 - 2 * N5 - 4 - 2 * self.dlt56)
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint function values for the candidate solution."""
        hx_list = self.get_eq_cons(x)
        hx_values = np.array([np.abs(hval) - self.epsilon for hval in hx_list])
        gx_values = self.get_ineq_cons(x)
        return np.concatenate((hx_values, gx_values))

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Alias kept because the base class renamed get_cons."""
        return self.get_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate the candidate solution using the configured penalty function."""
        self.check_solution(x)
        if not isinstance(x[0], int):
            x = self.amend_position(x)
        list_objs = self.get_objs(x)
        list_cons = self.get_cons(x)
        return self.f_penalty(list_objs, list_cons)
