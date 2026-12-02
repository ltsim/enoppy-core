"""Mechanical engineering problems from the RWCO 2020 test suite."""

# Paper: Kumar et al., "A test-suite of non-convex constrained optimization
# problems from the real-world and some baseline results", Swarm and Evolutionary
# Computation 56:100693 (2020). DOI 10.1016/j.swevo.2020.100693
# Official code: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
# This module ports RC15 - RC33 from ``cec20_func_official.m`` (blocks
# ``if(prob_k == 15)`` ... ``if(prob_k == 33)``) plus its helper functions.

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.define import define, frozen
from enoppy.engineer import Engineer

from ._common import F_GLOBAL, RC_META, equality_as_inequality
from ._matlab_helpers import cons_bar10, obj11, truss_weight


def _as_float(x: np.ndarray | list[float]) -> np.ndarray:
    """Return ``x`` as a 1-D float array, never a view of the caller's data."""
    return np.atleast_1d(np.asarray(x, dtype=float)).copy()


@define(
    name=RC_META[15][0],
    bounds=np.array([(2.6, 3.6), (0.7, 0.8), (17, 28), (7.3, 8.3), (7.3, 8.3), (2.9, 3.9), (5, 5.5)]),
    n_dims=7,
    n_cons=11,
    n_ineq_cons=11,
    f_global=F_GLOBAL[15],
)
class WeightMinimizationSpeedReducerProblem(Engineer):
    """Weight minimization of a speed reducer. [x1, x2, ..., x7]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = (
            0.7854 * x[0] * x[1] ** 2 * (3.3333 * x[2] ** 2 + 14.9334 * x[2] - 43.0934)
            - 1.508 * x[0] * (x[5] ** 2 + x[6] ** 2)
            + 7.477 * (x[5] ** 3 + x[6] ** 3)
            + 0.7854 * (x[3] * x[5] ** 2 + x[4] * x[6] ** 2)
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        gx = np.zeros(11)
        gx[0] = -x[0] * x[1] ** 2 * x[2] + 27
        gx[1] = -x[0] * x[1] ** 2 * x[2] ** 2 + 397.5
        gx[2] = -x[1] * x[5] ** 4 * x[2] * x[3] ** (-3) + 1.93
        gx[3] = -x[1] * x[6] ** 4 * x[2] / x[4] ** 3 + 1.93
        gx[4] = 10 * x[5] ** (-3) * np.sqrt(16.91e6 + (745 * x[3] / (x[1] * x[2])) ** 2) - 1100
        gx[5] = 10 * x[6] ** (-3) * np.sqrt(157.5e6 + (745 * x[4] / (x[1] * x[2])) ** 2) - 850
        gx[6] = x[1] * x[2] - 40
        gx[7] = -x[0] / x[1] + 5
        gx[8] = x[0] / x[1] - 12
        gx[9] = 1.5 * x[5] - x[3] + 1.9
        gx[10] = 1.1 * x[6] - x[4] + 1.9
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[16][0], bounds=np.array([(0.001, 5.0)] * 14), n_dims=14, n_cons=15, n_ineq_cons=15, f_global=F_GLOBAL[16])
class OptimalDesignIndustrialRefrigerationSystemProblem(Engineer):
    """Optimal design of an industrial refrigeration system. [x1, x2, ..., x14]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = (
            63098.88 * x[1] * x[3] * x[11]
            + 5441.5 * x[1] ** 2 * x[11]
            + 115055.5 * x[1] ** 1.664 * x[5]
            + 6172.27 * x[1] ** 2 * x[5]
            + 63098.88 * x[0] * x[2] * x[10]
            + 5441.5 * x[0] ** 2 * x[10]
            + 115055.5 * x[0] ** 1.664 * x[4]
            + 6172.27 * x[0] ** 2 * x[4]
            + 140.53 * x[0] * x[10]
            + 281.29 * x[2] * x[10]
            + 70.26 * x[0] ** 2
            + 281.29 * x[0] * x[2]
            + 281.29 * x[2] ** 2
            + 14437 * x[7] ** 1.8812 * x[11] ** 0.3424 * x[9] * x[13] ** (-1) * x[0] ** 2 * x[6] * x[8] ** (-1)
            + 20470.2 * x[6] ** 2.893 * x[10] ** 0.316 * x[0] ** 2
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        gx = np.zeros(15)
        gx[0] = 1.524 * x[6] ** (-1) - 1
        gx[1] = 1.524 * x[7] ** (-1) - 1
        gx[2] = 0.07789 * x[0] - 2 * x[6] ** (-1) * x[8] - 1
        gx[3] = 7.05305 * x[8] ** (-1) * x[0] ** 2 * x[9] * x[7] ** (-1) * x[1] ** (-1) * x[13] ** (-1) - 1
        gx[4] = 0.0833 / x[12] * x[13] - 1
        gx[5] = 0.04771 * x[9] * x[7] ** 1.8812 * x[11] ** 0.3424 - 1
        gx[6] = 0.0488 * x[8] * x[6] ** 1.893 * x[10] ** 0.316 - 1
        gx[7] = 0.0099 * x[0] / x[2] - 1
        gx[8] = 0.0193 * x[1] / x[3] - 1
        gx[9] = 0.0298 * x[0] / x[4] - 1
        gx[10] = 47.136 * x[1] ** 0.333 / x[9] * x[11] - 1.333 * x[7] * x[12] ** 2.1195 + 62.08 * x[12] ** 2.1195 * x[7] ** 0.2 / (x[11] * x[9]) - 1
        gx[11] = 0.056 * x[1] / x[5] - 1
        gx[12] = 2 / x[8] - 1
        gx[13] = 2 / x[9] - 1
        gx[14] = x[11] / x[10] - 1
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[17][0], bounds=np.array([(0.05, 2.0), (0.25, 1.3), (2.0, 15.0)]), n_dims=3, n_cons=4, n_ineq_cons=4, f_global=F_GLOBAL[17])
class TensionCompressionSpringDesignProblem(Engineer):
    """Tension/compression spring design (case 1). [x1, x2, x3].

    The official evaluator computes four inequalities even though ``Cal_par.m``
    declares three; the code wins.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = x[0] ** 2 * x[1] * (x[2] + 2)
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        gx = np.zeros(4)
        gx[0] = 1 - (x[1] ** 3 * x[2]) / (71785 * x[0] ** 4)
        gx[1] = (4 * x[1] ** 2 - x[0] * x[1]) / (12566 * (x[1] * x[0] ** 3 - x[0] ** 4)) + 1 / (5108 * x[0] ** 2) - 1
        gx[2] = 1 - 140.45 * x[0] / (x[1] ** 2 * x[2])
        gx[3] = (x[0] + x[1]) / 1.5 - 1
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[18][0], bounds=np.array([(0.51, 99.49), (0.51, 99.49), (10.0, 200), (10.0, 200)]), n_dims=4, n_cons=4, n_ineq_cons=4, f_global=F_GLOBAL[18])
class PressureVesselDesignProblem(Engineer):
    """Pressure vessel design. [x1, x2, x3, x4].

    ``x1`` and ``x2`` are rounded to multiples of 0.0625 inside the evaluator,
    exactly like the MATLAB black box.
    """

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Snap the two thickness variables to the 0.0625 grid MATLAB rounds to."""
        x = _as_float(x)
        x[0] = np.round(x[0] / 0.0625)
        x[1] = np.round(x[1] / 0.0625)
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = self.amend_position(x)
        z1 = 0.0625 * x[0]
        z2 = 0.0625 * x[1]
        f1 = 0.6224 * z1 * x[2] * x[3] + 1.7781 * z2 * x[2] ** 2 + 3.1661 * z1**2 * x[3] + 19.84 * z1**2 * x[2]
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = self.amend_position(x)
        z1 = 0.0625 * x[0]
        z2 = 0.0625 * x[1]
        gx = np.zeros(4)
        gx[0] = -z1 + 0.0193 * x[2]
        gx[1] = -z2 + 0.00954 * x[2]
        gx[2] = -np.pi * x[2] ** 2 * x[3] - (4 / 3) * np.pi * x[2] ** 3 + 1296000
        gx[3] = x[3] - 240
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[19][0], bounds=np.array([(0.125, 2), (0.1, 10), (0.1, 10), (0.1, 2)]), n_dims=4, n_cons=5, n_ineq_cons=5, f_global=F_GLOBAL[19])
class WeldedBeamDesignProblem(Engineer):
    """Welded beam design. [x1, x2, x3, x4]."""

    P: Final[int] = 6000
    L: Final[int] = 14
    DELTA_MAX: Final[float] = 0.25
    E: Final[float] = 30000000.0
    G: Final[float] = 12000000.0
    T_MAX: Final[int] = 13600
    SIGMA_MAX: Final[int] = 30000

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = 1.10471 * x[0] ** 2 * x[1] + 0.04811 * x[2] * x[3] * (14 + x[1])
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        P, L = self.P, self.L
        Pc = 4.013 * self.E * np.sqrt(x[2] ** 2 * x[3] ** 6 / 30) / L**2 * (1 - x[2] / (2 * L) * np.sqrt(self.E / (4 * self.G)))
        sigma = 6 * P * L / (x[3] * x[2] ** 2)
        delta = 6 * P * L**3 / (self.E * x[2] ** 2 * x[3])
        J = 2 * (np.sqrt(2) * x[0] * x[1] * (x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4))
        R = np.sqrt(x[1] ** 2 / 4 + (x[0] + x[2]) ** 2 / 4)
        M = P * (L + x[1] / 2)
        ttt = M * R / J
        tt = P / (np.sqrt(2) * x[0] * x[1])
        t = np.sqrt(tt**2 + 2 * tt * ttt * x[1] / (2 * R) + ttt**2)
        gx = np.zeros(5)
        gx[0] = t - self.T_MAX
        gx[1] = sigma - self.SIGMA_MAX
        gx[2] = x[0] - x[3]
        gx[3] = delta - self.DELTA_MAX
        gx[4] = P - Pc
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[20][0], bounds=np.array([(0.0, 1.0), (0.0, 1.0)]), n_dims=2, n_cons=3, n_ineq_cons=3, f_global=F_GLOBAL[20])
class ThreeBarTrussDesignProblem(Engineer):
    """Three-bar truss design problem. [x1, x2]."""

    PP: Final[int] = 2
    XICHMA: Final[int] = 2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = (2 * np.sqrt(2) * x[0] + x[1]) * 100
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        gx = np.zeros(3)
        gx[0] = (np.sqrt(2) * x[0] + x[1]) / (np.sqrt(2) * x[0] ** 2 + 2 * x[0] * x[1]) * self.PP - self.XICHMA
        gx[1] = x[1] / (np.sqrt(2) * x[0] ** 2 + 2 * x[0] * x[1]) * self.PP - self.XICHMA
        gx[2] = 1 / (np.sqrt(2) * x[1] + x[0]) * self.PP - self.XICHMA
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[21][0], bounds=np.array([(60, 80.99), (90, 110.99), (1, 3.99), (0, 1000.99), (2, 9.99)]), n_dims=5, n_cons=8, n_ineq_cons=8, f_global=F_GLOBAL[21])
class MultipleDiskClutchBrakeDesignProblem(Engineer):
    """Multiple disk clutch brake design problem. [x1, x2, x3, x4, x5].

    The official evaluator computes eight inequalities even though
    ``Cal_par.m`` declares seven; the code wins.
    """

    MF: Final[int] = 3
    MS: Final[int] = 40
    IZ: Final[int] = 55
    N: Final[int] = 250
    TMAX: Final[int] = 15
    S: Final[float] = 1.5
    DELTA: Final[float] = 0.5
    VSRMAX: Final[int] = 10
    RHO: Final[float] = 7.8e-06
    PMAX: Final[int] = 1
    MU: Final[float] = 0.6
    LMAX: Final[int] = 30
    DELR: Final[int] = 20

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = np.pi * (x[1] ** 2 - x[0] ** 2) * x[2] * (x[4] + 1) * self.RHO
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        Rsr = 2 / 3 * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 * x[0] ** 2)
        Vsr = np.pi * Rsr * self.N / 30
        A = np.pi * (x[1] ** 2 - x[0] ** 2)
        Prz = x[3] / A
        w = np.pi * self.N / 30
        Mh = 2 / 3 * self.MU * x[3] * x[4] * (x[1] ** 3 - x[0] ** 3) / (x[1] ** 2 - x[0] ** 2)
        T = self.IZ * w / (Mh + self.MF)
        gx = np.zeros(8)
        gx[0] = -x[1] + x[0] + self.DELR
        gx[1] = (x[4] + 1) * (x[2] + self.DELTA) - self.LMAX
        gx[2] = Prz - self.PMAX
        gx[3] = Prz * Vsr - self.PMAX * self.VSRMAX
        gx[4] = Vsr - self.VSRMAX
        gx[5] = T - self.TMAX
        gx[6] = self.S * self.MS - Mh
        gx[7] = -T
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(
    name=RC_META[22][0],
    bounds=np.array([(16.51, 96.49), (13.51, 54.49), (13.51, 51.49), (16.51, 46.49), (13.51, 51.49), (47.51, 124.49), (0.51, 3.49), (0.51, 6.49), (0.51, 6.49)]),
    n_dims=9,
    n_cons=11,
    n_eq_cons=1,
    n_ineq_cons=10,
    f_global=F_GLOBAL[22],
)
class PlanetaryGearTrainDesignOptimizationProblem(Engineer):
    """Planetary gear train design optimization problem. [x1, x2, ..., x9].

    All nine variables are rounded (``x = round(abs(x))`` in MATLAB); the last
    two index the number of planets ``Pind = [3, 4, 5]`` and the modules
    ``mind = [1.75, 2, 2.25, 2.5, 2.75, 3.0]`` with MATLAB 1-based indexing.
    """

    PIND: Final[np.ndarray] = frozen(np.array([3, 4, 5], dtype=float))
    MIND: Final[np.ndarray] = frozen([1.75, 2.0, 2.25, 2.5, 2.75, 3.0])
    DMAX: Final[int] = 220
    DLT22: Final[float] = 0.5
    DLT33: Final[float] = 0.5
    DLT55: Final[float] = 0.5
    DLT35: Final[float] = 0.5
    DLT34: Final[float] = 0.5
    DLT56: Final[float] = 0.5

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round every variable to an integer, mirroring ``round(abs(x))``."""
        x = np.abs(_as_float(x))
        x = np.round(x)
        x[6] = min(max(x[6], 1), 3)
        x[7] = min(max(x[7], 1), 6)
        x[8] = min(max(x[8], 1), 6)
        return x

    def _teeth_and_moduli(self, x: np.ndarray) -> tuple[float, ...]:
        """Split an amended solution into tooth counts, planet count and modules."""
        N1, N2, N3, N4, N5, N6 = x[:6]
        p = self.PIND[int(x[6]) - 1]
        m1 = self.MIND[int(x[7]) - 1]
        m2 = self.MIND[int(x[8]) - 1]
        return N1, N2, N3, N4, N5, N6, p, m1, m2

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        N1, N2, N3, N4, _N5, N6, _, _, _ = self._teeth_and_moduli(self.amend_position(x))
        i1 = N6 / N4
        i01 = 3.11
        i2 = N6 * (N1 * N3 + N2 * N4) / (N1 * N3 * (N6 - N4))
        i02 = 1.84
        iR = -(N2 * N6 / (N1 * N3))
        i0R = -3.11
        f1 = max(i1 - i01, i2 - i02, iR - i0R)
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the raw equality constraint values h(x)."""
        _N1, _N2, _N3, N4, _N5, N6, p, _, _ = self._teeth_and_moduli(self.amend_position(x))
        hx = np.remainder(N6 - N4, p)
        return np.atleast_1d(np.asarray(hx, dtype=float)).ravel()

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        N1, N2, N3, N4, N5, N6, p, m1, m2 = self._teeth_and_moduli(self.amend_position(x))
        gx = np.zeros(10)
        gx[0] = m2 * (N6 + 2.5) - self.DMAX
        gx[1] = m1 * (N1 + N2) + m1 * (N2 + 2) - self.DMAX
        gx[2] = m2 * (N4 + N5) + m2 * (N5 + 2) - self.DMAX
        gx[3] = np.abs(m1 * (N1 + N2) - m2 * (N6 - N3)) - m1 - m2
        gx[4] = -((N1 + N2) * np.sin(np.pi / p) - N2 - 2 - self.DLT22)
        gx[5] = -((N6 - N3) * np.sin(np.pi / p) - N3 - 2 - self.DLT33)
        gx[6] = -((N4 + N5) * np.sin(np.pi / p) - N5 - 2 - self.DLT55)
        arg = ((N6 - N3) ** 2 + (N4 + N5) ** 2 - (N3 + N5) ** 2) / (2 * (N6 - N3) * (N4 + N5))
        if np.abs(arg) > 1 or not np.isfinite(arg):
            gx[7] = 1e6
        else:
            beta = np.arccos(arg)
            gx[7] = (N3 + N5 + 2 + self.DLT35) ** 2 - ((N6 - N3) ** 2 + (N4 + N5) ** 2 - 2 * (N6 - N3) * (N4 + N5) * np.cos(2 * np.pi / p - beta))
        gx[8] = -(N6 - 2 * N3 - N4 - 4 - 2 * self.DLT34)
        gx[9] = -(N6 - N4 - 2 * N5 - 4 - 2 * self.DLT56)
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        x = self.amend_position(x)
        hx_values = equality_as_inequality(self.equalities(x), self.epsilon)
        gx_values = self.inequalities(x)
        return np.concatenate((hx_values.ravel(), gx_values.ravel()))


@define(name=RC_META[23][0], bounds=np.array([(0, 60.0), (0, 60.0), (0, 90.0), (0, 90.0), (0, 90.0)]), n_dims=5, n_cons=11, n_eq_cons=3, n_ineq_cons=8, f_global=F_GLOBAL[23])
class StepConePulleyProblem(Engineer):
    """Step-cone pulley problem. [x1, x2, x3, x4, x5]."""

    N: Final[int] = 350
    N1: Final[int] = 750
    N2: Final[int] = 450
    N3: Final[int] = 250
    N4: Final[int] = 150
    RHO: Final[int] = 7200
    A: Final[int] = 3
    MU: Final[float] = 0.35
    S: Final[float] = 1750000.0
    T: Final[float] = 0.008

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        d1, d2, d3, d4, w = x * 1e-3
        f1 = (
            self.RHO
            * w
            * np.pi
            / 4
            * (d1**2 * (1 + (self.N1 / self.N) ** 2) + d2**2 * (1 + (self.N2 / self.N) ** 2) + d3**2 * (1 + (self.N3 / self.N) ** 2) + d4**2 * (1 + (self.N4 / self.N) ** 2))
        )
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the raw equality constraint values h(x)."""
        x = _as_float(x)
        d1, d2, d3, d4 = x[:4] * 1e-3
        C1 = np.pi * d1 / 2 * (1 + self.N1 / self.N) + (self.N1 / self.N - 1) ** 2 * d1**2 / (4 * self.A) + 2 * self.A
        C2 = np.pi * d2 / 2 * (1 + self.N2 / self.N) + (self.N2 / self.N - 1) ** 2 * d2**2 / (4 * self.A) + 2 * self.A
        C3 = np.pi * d3 / 2 * (1 + self.N3 / self.N) + (self.N3 / self.N - 1) ** 2 * d3**2 / (4 * self.A) + 2 * self.A
        C4 = np.pi * d4 / 2 * (1 + self.N4 / self.N) + (self.N4 / self.N - 1) ** 2 * d4**2 / (4 * self.A) + 2 * self.A
        return np.array([C1 - C2, C1 - C3, C1 - C4])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        d1, d2, d3, d4, w = x * 1e-3
        ratios = np.array([self.N1 / self.N, self.N2 / self.N, self.N3 / self.N, self.N4 / self.N])
        diam = np.array([d1, d2, d3, d4])
        speeds = np.array([self.N1, self.N2, self.N3, self.N4], dtype=float)
        args = np.clip((ratios - 1) * diam / (2 * self.A), -1.0, 1.0)
        ang = np.pi - 2 * np.arcsin(args)
        Rk = np.exp(self.MU * ang)
        Pk = self.S * self.T * w * (1 - np.exp(-self.MU * ang)) * np.pi * diam * speeds / 60
        gx = np.zeros(8)
        gx[:4] = -Rk + 2
        gx[4:] = -Pk + (0.75 * 745.6998)
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        hx_values = equality_as_inequality(self.equalities(x).ravel(), self.epsilon)
        gx_values = self.inequalities(x).ravel()
        return np.concatenate((hx_values, gx_values))


@define(
    name=RC_META[24][0], bounds=np.array([(10, 150), (10, 150), (100, 200), (0, 50), (10, 150), (100, 300), (1, 3.14)]), n_dims=7, n_cons=7, n_ineq_cons=7, f_global=F_GLOBAL[24]
)
class RobotGripperProblem(Engineer):
    """Robot gripper problem. [a, b, c, e, ff, l, delta].

    The objective is ``-OBJ11(x, 2) - OBJ11(x, 1)`` where ``OBJ11`` runs a
    bounded 1-D minimization (see :func:`obj11`). Non-finite objective or
    constraint entries are replaced by 1e4, like the MATLAB guard on imaginary
    values.
    """

    YMIN: Final[int] = 50
    YMAX: Final[int] = 100
    YG: Final[int] = 150
    ZMAX: Final[float] = 99.9999

    @staticmethod
    def _sanitize(value: np.ndarray | float) -> np.ndarray:
        """Replace non-finite entries with 1e4 (MATLAB guards ``imag(...) ~= 0``)."""
        value = np.atleast_1d(np.asarray(value, dtype=float)).ravel()
        return np.where(np.isfinite(value), value, 1e4)

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        with np.errstate(all="ignore"):
            try:
                f1 = -obj11(x, 2) - obj11(x, 1)
            except Exception:
                f1 = np.nan
        return self._sanitize(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        a, b, c, e, ff, arm, delta = x
        Zmax = self.ZMAX
        with np.errstate(all="ignore"):
            beta_0 = np.arccos((b**2 + arm**2 + e**2 - a**2) / (2 * b * np.sqrt(arm**2 + e**2))) - np.arctan(e / arm)
            beta_m = np.arccos((b**2 + (arm - Zmax) ** 2 + e**2 - a**2) / (2 * b * np.sqrt((arm - Zmax) ** 2 + e**2))) - np.arctan(e / (arm - Zmax))
            Yxmin = 2 * (e + ff + c * np.sin(beta_m + delta))
            Yxmax = 2 * (e + ff + c * np.sin(beta_0 + delta))
            gx = np.zeros(7)
            gx[0] = Yxmin - self.YMIN
            gx[1] = -Yxmin
            gx[2] = self.YMAX - Yxmax
            gx[3] = Yxmax - self.YG
            gx[4] = arm**2 + e**2 - (a + b) ** 2
            gx[5] = b**2 - (a - e) ** 2 - (arm - Zmax) ** 2
            gx[6] = Zmax - arm
            return self._sanitize(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[25][0], bounds=np.array([(1, 16), (1, 16), (1e-06, 16 * 1e-06), (1, 16)]), n_dims=4, n_cons=7, n_ineq_cons=7, f_global=F_GLOBAL[25])
class HydrostaticThrustBearingDesignProblem(Engineer):
    """Hydro-static thrust bearing design problem. [R, Ro, mu, Q]."""

    GAMMA: Final[float] = 0.0307
    C: Final[float] = 0.5
    NN: Final[float] = -3.55
    C1: Final[float] = 10.04
    WS: Final[int] = 101000
    PMAX: Final[int] = 1000
    DELTMAX: Final[int] = 50
    HMIN: Final[float] = 0.001
    GG: Final[float] = 386.4
    N: Final[int] = 750

    def _bearing_state(self, x: np.ndarray) -> tuple[float, float, float, float, float]:
        """Compute the intermediate bearing quantities (delT, Ef, h, Po, W)."""
        R, Ro, mu, Q = _as_float(x)
        P = (np.log10(np.log10(8.122e6 * mu + 0.8)) - self.C1) / self.NN
        delT = 2 * (10**P - 560)
        Ef = 9336 * Q * self.GAMMA * self.C * delT
        h = (2 * np.pi * self.N / 60) ** 2 * 2 * np.pi * mu / Ef * (R**4 / 4 - Ro**4 / 4) - 1e-5
        Po = (6 * mu * Q / (np.pi * h**3)) * np.log(R / Ro)
        W = np.pi * Po / 2 * (R**2 - Ro**2) / (np.log(R / Ro) - 1e-5)
        return delT, Ef, h, Po, W

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        Q = x[3]
        with np.errstate(all="ignore"):
            _, Ef, _, Po, _ = self._bearing_state(x)
            f1 = (Q * Po / 0.7 + Ef) / 12
        return RobotGripperProblem._sanitize(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        R, Ro, _mu, Q = x
        with np.errstate(all="ignore"):
            delT, _, h, Po, W = self._bearing_state(x)
            gx = np.zeros(7)
            gx[0] = self.WS - W
            gx[1] = Po - self.PMAX
            gx[2] = delT - self.DELTMAX
            gx[3] = self.HMIN - h
            gx[4] = Ro - R
            gx[5] = self.GAMMA / (self.GG * Po) * (Q / (2 * np.pi * R * h)) - 0.001
            gx[6] = W / (np.pi * (R**2 - Ro**2) + 1e-5) - 5000
        return RobotGripperProblem._sanitize(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[26][0], bounds=np.array([(6.51, 76.49)] * 8 + [(0.51, 4.49)] * 4 + [(0.51, 9.49)] * 10), n_dims=22, n_cons=86, n_ineq_cons=86, f_global=F_GLOBAL[26])
class FourStageGearBoxProblem(Engineer):
    """Four-stage gear box problem. [x1, x2, ..., x22].

    All 22 variables are rounded. Variables 9-12 index the face widths
    ``Pvalue = [3.175, 5.715, 8.255, 12.7]`` and variables 13-22 index the
    coordinates ``XYvalue = [12.7, 25.4, ..., 114.3]``, both with MATLAB
    1-based indexing.
    """

    PVALUE: Final[np.ndarray] = frozen([3.175, 5.715, 8.255, 12.7])
    XYVALUE: Final[np.ndarray] = frozen([12.7, 25.4, 38.1, 50.8, 63.5, 76.2, 88.9, 101.6, 114.3])
    CRMIN: Final[float] = 1.4
    DMIN: Final[float] = 25.4
    PHI: Final[float] = 20 * np.pi / 180
    W: Final[float] = 55.9
    JR: Final[float] = 0.2
    KM: Final[float] = 1.6
    KO: Final[float] = 1.5
    LMAX: Final[int] = 127
    SIGMA_H: Final[int] = 3290
    SIGMA_N: Final[int] = 2090
    W1: Final[int] = 5000
    WMIN: Final[int] = 245
    WMAX: Final[int] = 255
    CP: Final[int] = 464

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round every variable and clamp the table indices into range."""
        x = np.round(_as_float(x))
        x[8:12] = np.clip(x[8:12], 1, 4)
        x[12:22] = np.clip(x[12:22], 1, 9)
        return x

    def _gear_terms(self, x: np.ndarray) -> tuple[tuple[float, ...], tuple[float, ...], tuple[float, ...], tuple[float, float, float, float]]:
        """Unpack an amended solution into tooth counts, widths and coordinates."""
        Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4 = x[:8]
        b1 = self.PVALUE[int(x[8]) - 1]
        b2 = self.PVALUE[int(x[9]) - 1]
        b3 = self.PVALUE[int(x[10]) - 1]
        b4 = self.PVALUE[int(x[11]) - 1]
        xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4 = self.XYVALUE[x[12:22].astype(int) - 1]
        c1 = np.sqrt((xg1 - xp1) ** 2 + (yg1 - yp1) ** 2)
        c2 = np.sqrt((xg2 - xp1) ** 2 + (yg2 - yp1) ** 2)
        c3 = np.sqrt((xg3 - xp1) ** 2 + (yg3 - yp1) ** 2)
        c4 = np.sqrt((xg4 - xp1) ** 2 + (yg4 - yp1) ** 2)
        return (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), (xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4), (c1, c2, c3, c4)

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), _, (c1, c2, c3, c4) = self._gear_terms(self.amend_position(x))
        f1 = (
            np.pi
            / 1000
            * (
                b1 * c1**2 * (Np1**2 + Ng1**2) / (Np1 + Ng1) ** 2
                + b2 * c2**2 * (Np2**2 + Ng2**2) / (Np2 + Ng2) ** 2
                + b3 * c3**2 * (Np3**2 + Ng3**2) / (Np3 + Ng3) ** 2
                + b4 * c4**2 * (Np4**2 + Ng4**2) / (Np4 + Ng4) ** 2
            )
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), coords, (c1, c2, c3, c4) = self._gear_terms(self.amend_position(x))
        xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4 = coords
        phi, W, JR, Km, Ko = self.PHI, self.W, self.JR, self.KM, self.KO
        sigma_N, sigma_H, Cp = self.SIGMA_N, self.SIGMA_H, self.CP
        bend_rhs = sigma_N * JR / (0.0167 * W * Ko * Km)
        cont_rhs = (sigma_H / Cp) ** 2 * (np.sin(phi) * np.cos(phi)) / (0.0334 * W * Ko * Km)
        ratio2 = Np1 * Np2 / (Ng1 * Ng2)
        ratio3 = Np1 * Np2 * Np3 / (Ng1 * Ng2 * Ng3)

        def root_load(n_p: float, n_g: float, b: float, c: float, front: float) -> tuple[float, float]:
            total = n_p + n_g
            pinion_bending = (front + 2 * c * n_p / total) * (total**2 / (4 * b * c**2 * n_p)) - bend_rhs
            surface_durability = (front + 2 * c * n_p / total) * (total**3 / (4 * b * c**2 * n_g * n_p**2)) - cont_rhs
            return pinion_bending, surface_durability

        def undercut(n_p: float, n_g: float) -> float:
            return float(
                self.CRMIN * np.pi * np.cos(phi)
                - n_p * np.sqrt(np.sin(phi) ** 2 / 4 + 1 / n_p + (1 / n_p) ** 2)
                - n_g * np.sqrt(np.sin(phi) ** 2 / 4 + 1 / n_g + (1 / n_g) ** 2)
                + np.sin(phi) * (n_p + n_g) / 2
            )

        stages = [
            (Np1, Ng1, b1, c1, 366000 / (np.pi * self.W1)),
            (Np2, Ng2, b2, c2, 366000 * (Np1 / Ng1) / (np.pi * self.W1)),
            (Np3, Ng3, b3, c3, 366000 * ratio2 / (np.pi * self.W1)),
            (Np4, Ng4, b4, c4, 366000 * ratio3 / (np.pi * self.W1)),
        ]
        gx = np.zeros(86)
        k = 0
        for n_p, n_g, b, c, front in stages:
            gx[k], gx[k + 1] = root_load(n_p, n_g, b, c, front)
            k += 2
        for n_p, n_g, *_ in stages:
            gx[k] = undercut(n_p, n_g)
            k += 1
        for n_p, n_g, _, c, *_ in stages:
            total = n_p + n_g
            gx[k] = self.DMIN - 2 * c * n_p / total
            gx[k + 1] = self.DMIN - 2 * c * n_g / total
            k += 2
        # pinion envelope: x then y, clearance (Np+2)*c/(Np+Ng) per stage
        pinion_clear = [(Np1 + 2) * c1 / (Np1 + Ng1), (Np2 + 2) * c2 / (Np2 + Ng2), (Np3 + 2) * c3 / (Np3 + Ng3), (Np4 + 2) * c4 / (Np4 + Ng4)]
        pinion_x = [xp1, xg2, xg3, xg4]
        pinion_y = [yp1, yg2, yg3, yg4]
        for vals, pos in ((pinion_clear, pinion_x), (pinion_clear, pinion_y)):
            for v, p in zip(vals, pos, strict=False):
                gx[k] = p + v - self.LMAX
                k += 1
        for vals, neg in ((pinion_clear, pinion_x), (pinion_clear, pinion_y)):
            for v, p in zip(vals, neg, strict=False):
                gx[k] = -p + v
                k += 1
        # gear envelope: x then y, clearance (Ng+2)*c/(Np+Ng) per stage
        gear_clear = [(Ng1 + 2) * c1 / (Np1 + Ng1), (Ng2 + 2) * c2 / (Np2 + Ng2), (Ng3 + 2) * c3 / (Np3 + Ng3), (Ng4 + 2) * c4 / (Np4 + Ng4)]
        gear_x = [xg1, xg2, xg3, xg4]
        gear_y = [yg1, yg2, yg3, yg4]
        for vals, pos in ((gear_clear, gear_x), (gear_clear, gear_y)):
            for v, p in zip(vals, pos, strict=False):
                gx[k] = p + v - self.LMAX
                k += 1
        for vals, neg in ((gear_clear, gear_x), (gear_clear, gear_y)):
            for v, p in zip(vals, neg, strict=False):
                gx[k] = -p + v
                k += 1
        # gear-tooth-interference polynomial constraints, one block per width choice
        sums = np.array([Np1 + Ng1, Np2 + Ng2, Np3 + Ng3, Np4 + Ng4], dtype=float)
        cs = np.array([c1, c2, c3, c4], dtype=float)
        bs = np.array([b1, b2, b3, b4], dtype=float)
        blocks = [
            (0.945, (5.715, 8.255, 12.70), -1.0),
            (0.646, (3.175, 8.255, 12.70), +1.0),
            (0.504, (3.175, 5.715, 12.70), -1.0),
            (0.0, (3.175, 5.715, 8.255), +1.0),
            (-1.812, (5.715, 8.255, 12.70), -1.0),
            (-0.945, (3.175, 8.255, 12.70), +1.0),
            (-0.646, (3.175, 5.715, 12.70), -1.0),
            (-0.504, (3.175, 5.715, 8.255), +1.0),
        ]
        for coef, roots, sign in blocks:
            for i in range(4):
                poly = np.prod(bs[i] - np.array(roots))
                # The official MATLAB block has two copy-paste quirks in the
                # -0.646 group: g79 uses (Np2+Ng3) and g80 uses (Np3+Ng4).
                su = sums[i]
                if coef == -0.646 and i == 2:
                    su = Np2 + Ng3
                elif coef == -0.646 and i == 3:
                    su = Np3 + Ng4
                gx[k] = sign * (coef * cs[i] - su) * poly
                k += 1
        ratio_total = (Np1 * Np2 * Np3 * Np4) / (Ng1 * Ng2 * Ng3 * Ng4)
        gx[k] = self.WMIN - self.W1 * ratio_total
        gx[k + 1] = -self.WMAX + self.W1 * ratio_total
        k += 2
        # MATLAB: g(g==inf)=1e6; g(g==-inf)=1e6; NaN is left alone by that guard
        gx[np.isinf(gx)] = 1e6
        assert k == 86, f"constraint count mismatch: {k}"
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[27][0], bounds=np.array([(6.45e-05, 0.005)] * 10), n_dims=10, n_cons=3, n_ineq_cons=3, f_global=F_GLOBAL[27])
class TenBarTrussDesignProblem(Engineer):
    """10-bar truss design problem. [A1, A2, ..., A10] cross-section areas.

    Objective is the truss weight (:func:`truss_weight`); constraints are the
    three natural-frequency ratios (:func:`cons_bar10`).
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        return np.array([truss_weight(x)])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        return np.atleast_1d(cons_bar10(x)).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(
    name=RC_META[28][0],
    bounds=np.array([(125, 150), (10.5, 31.5), (4.51, 50.49), (0.515, 0.6), (0.515, 0.6), (0.4, 0.5), (0.6, 0.7), (0.3, 0.4), (0.02, 0.1), (0.6, 0.85)]),
    n_dims=10,
    n_cons=9,
    n_ineq_cons=9,
    f_global=F_GLOBAL[28],
)
class RollingElementBearingProblem(Engineer):
    """Rolling element bearing design problem. [Dm, Db, Z, fi, fo, KDmin, KDmax, eps, e, chi].

    ``Z`` (number of rolling elements) is rounded inside the evaluator.
    """

    #: Pitch diameter ``D`` of the official block.
    D: Final[int] = 160
    #: Ball diameter ``d``; spelled out so the upper-case name does not fold into ``D``.
    D_BALL: Final[int] = 90
    #: Ball width ``Bw``.
    BW: Final[int] = 30

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round the integer number of rolling elements."""
        x = _as_float(x)
        x[2] = np.round(x[2])
        return x

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = self.amend_position(x)
        Dm, Db, Z = x[0], x[1], x[2]
        fi, fo = x[3], x[4]
        D, d = self.D, self.D_BALL
        with np.errstate(all="ignore"):
            T = D - d - 2 * Db
            arg = ((D - d) * 0.5 - 0.75 * T) ** 2 + (0.5 * D - 0.25 * T - Db) ** 2 - (0.5 * d + 0.25 * T) ** 2
            den = 2 * (0.5 * (D - d) - 0.75 * T) * (0.5 * D - 0.25 * T - Db)
            2 * np.pi - 2 * np.arccos(arg / den)
            gamma = Db / Dm
            fc = (
                37.91
                * (1 + (1.04 * ((1 - gamma) / (1 + gamma)) ** 1.72 * (fi * (2 * fo - 1) / (fo * (2 * fi - 1))) ** 0.41) ** (10 / 3)) ** (-0.3)
                * (gamma**0.3 * (1 - gamma) ** 1.39 / (1 + gamma) ** (1 / 3))
                * (2 * fi / (2 * fi - 1)) ** 0.41
            )
            f1 = fc * Z ** (2 / 3) * Db**1.8
            if Db > 25.4:
                f1 = 3.647 * fc * Z ** (2 / 3) * Db**1.4
        return RobotGripperProblem._sanitize(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = self.amend_position(x)
        Dm, Db, Z = x[0], x[1], x[2]
        fi, fo, KDmin, KDmax, eps, e, chi = x[3:]
        D, d, Bw = self.D, self.D_BALL, self.BW
        with np.errstate(all="ignore"):
            T = D - d - 2 * Db
            num = ((D - d) * 0.5 - 0.75 * T) ** 2 + (0.5 * D - 0.25 * T - Db) ** 2 - (0.5 * d + 0.25 * T) ** 2
            den = 2 * (0.5 * (D - d) - 0.75 * T) * (0.5 * D - 0.25 * T - Db)
            phi_o = 2 * np.pi - 2 * np.arccos(num / den)
            arg = np.clip(Db / Dm, -1.0, 1.0)
            gx = np.zeros(9)
            gx[0] = Z - 1 - phi_o / (2 * np.arcsin(arg))
            gx[1] = KDmin * (D - d) - 2 * Db
            gx[2] = 2 * Db - KDmax * (D - d)
            gx[3] = chi * Bw - Db
            gx[4] = 0.5 * (D + d) - Dm
            gx[5] = Dm - (0.5 + e) * (D + d)
            gx[6] = eps * Db - 0.5 * (D - Dm - Db)
            gx[7] = 0.515 - fi
            gx[8] = 0.515 - fo
        return RobotGripperProblem._sanitize(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[29][0], bounds=np.array([(20, 50), (1, 10), (20, 50), (0.1, 60)]), n_dims=4, n_cons=1, n_ineq_cons=1, f_global=F_GLOBAL[29])
class GasTransmissionCompressorDesignProblem(Engineer):
    """Gas transmission compressor design problem. [x1, x2, x3, x4]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = 8.61e5 * x[0] ** 0.5 * x[1] * x[2] ** (-2 / 3) * x[3] ** (-1 / 2) + 3.69e4 * x[2] + 7.72e8 * x[0] ** (-1) * x[1] ** 0.219 - 765.43e6 * x[0] ** (-1)
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        gx = x[3] * x[1] ** (-2) + x[1] ** (-2) - 1
        return np.atleast_1d(np.asarray(gx, dtype=float)).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[30][0], bounds=np.array([(0.51, 70.49), (0.6, 3.0), (0.51, 42.49)]), n_dims=3, n_cons=8, n_ineq_cons=8, f_global=F_GLOBAL[30])
class TensionCompressionSpringCase2DesignProblem(Engineer):
    """Tension/compression spring design (case 2). [x1, x2, x3_index].

    ``x1`` (number of active coils) is rounded and ``x3`` indexes the wire
    diameter table ``d`` with MATLAB 1-based indexing.
    """

    #: Wire-diameter table ``d`` from the official MATLAB block (values kept verbatim).
    DIAMETERS: Final[np.ndarray] = frozen(
        [
            0.009,
            0.0095,
            0.0104,
            0.0118,
            0.0128,
            0.0132,
            0.014,
            0.015,
            0.0162,
            0.0173,
            0.018,
            0.02,
            0.023,
            0.025,
            0.028,
            0.032,
            0.035,
            0.041,
            0.047,
            0.054,
            0.063,
            0.072,
            0.08,
            0.092,
            0.0105,
            0.12,
            0.135,
            0.148,
            0.162,
            0.177,
            0.192,
            0.207,
            0.225,
            0.244,
            0.263,
            0.283,
            0.307,
            0.331,
            0.362,
            0.394,
            0.4375,
            0.5,
        ]
    )

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round coils and index, clamp the diameter-table index, keep x2 continuous."""
        x = _as_float(x)
        x[0] = np.round(x[0])
        x[2] = min(max(np.round(x[2]), 1), len(self.DIAMETERS))
        return x

    def _spring_state(self, x: np.ndarray) -> tuple[float, float, float, float, float]:
        """Compute (K, lf, sigp, cf) for an amended solution."""
        x1, x2 = x[0], x[1]
        x3 = self.DIAMETERS[int(x[2]) - 1]
        cf = (4 * x2 / x3 - 1) / (4 * x2 / x3 - 4) + 0.615 * x3 / x2
        K = 11.5e6 * x3**4 / (8 * x1 * x2**3)
        lf = 1000 / K + 1.05 * (x1 + 2) * x3
        sigp = 300 / K
        return x3, cf, K, lf, sigp

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = self.amend_position(x)
        with np.errstate(all="ignore"):
            x3, _cf, _K, _lf, _sigp = self._spring_state(x)
            f1 = (np.pi**2 * x[1] * x3**2 * (x[0] + 2)) / 4
        return RobotGripperProblem._sanitize(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = self.amend_position(x)
        x1, x2 = x[0], x[1]
        with np.errstate(all="ignore"):
            x3, cf, K, lf, sigp = self._spring_state(x)
            gx = np.zeros(8)
            gx[0] = (8000 * cf * x2) / (np.pi * x3**3) - 189000
            gx[1] = lf - 14
            gx[2] = 0.2 - x3
            gx[3] = x2 - 3
            gx[4] = 3 - x2 / x3
            gx[5] = sigp - 6
            gx[6] = sigp + 700 / K + 1.05 * (x1 + 2) * x3 - lf
            gx[7] = 1.25 - 700 / K
        return RobotGripperProblem._sanitize(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


@define(name=RC_META[31][0], bounds=np.array([(12.0, 60.0)] * 4), n_dims=4, n_cons=2, n_eq_cons=1, n_ineq_cons=1, f_global=F_GLOBAL[31])
class GearTrainDesignProblem(Engineer):
    """Gear train design problem. [x1, x2, x3, x4].

    The official evaluator computes ``g = zeros(ps,1)`` and ``h = zeros(ps,1)``,
    i.e. one trivial placeholder inequality and equality each (always 0, always
    feasible), matching the declared counts of ``Cal_par.m``.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = (1 / 6.931 - (x[0] * x[1]) / (x[2] * x[3])) ** 2
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (placeholder zero, as in MATLAB)."""
        return np.zeros(1)

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the equality constraint values (placeholder zero, as in MATLAB)."""
        return np.zeros(1)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        hx_values = equality_as_inequality(self.equalities(x).ravel(), self.epsilon)
        gx_values = self.inequalities(x).ravel()
        return np.concatenate((hx_values, gx_values))


@define(name=RC_META[32][0], bounds=np.array([(78, 102), (33, 45), (27, 45), (27, 45), (27, 45)]), n_dims=5, n_cons=6, n_ineq_cons=6, f_global=F_GLOBAL[32])
class HimmelblauConstrainedProblem(Engineer):
    """Himmelblau's constrained function. [x1, x2, x3, x4, x5]."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = _as_float(x)
        f1 = 5.3578547 * x[2] ** 2 + 0.8356891 * x[0] * x[4] + 37.293239 * x[0] - 40792.141
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = _as_float(x)
        G1 = 85.334407 + 0.0056858 * x[1] * x[4] + 0.0006262 * x[0] * x[3] - 0.0022053 * x[2] * x[4]
        G2 = 80.51249 + 0.0071317 * x[1] * x[4] + 0.0029955 * x[0] * x[1] + 0.0021813 * x[2] ** 2
        G3 = 9.300961 + 0.0047026 * x[2] * x[4] + 0.0012547 * x[0] * x[2] + 0.0019085 * x[2] * x[3]
        gx = np.zeros(6)
        gx[0] = G1 - 92
        gx[1] = -G1
        gx[2] = G2 - 110
        gx[3] = -G2 + 90
        gx[4] = G3 - 25
        gx[5] = -G3 + 20
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()


# --- Topology optimization (RC33) private FE helpers -------------------------

_TOPO_NELX = 3
_TOPO_NELY = 10
_TOPO_PENAL = 3


def _topo_lk() -> np.ndarray:
    """Element stiffness matrix of the bilinear Q4 element. Port of ``lk.m``."""
    E = 206000000.0
    nu = 0.3
    k = np.array(
        [
            1 / 2 - nu / 6,
            1 / 8 + nu / 8,
            -1 / 4 - nu / 12,
            -1 / 8 + 3 * nu / 8,
            -1 / 4 + nu / 12,
            -1 / 8 - nu / 8,
            nu / 6,
            1 / 8 - 3 * nu / 8,
        ]
    )
    return (
        E
        / (1 - nu**2)
        * np.array(
            [
                [k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7]],
                [k[1], k[0], k[7], k[6], k[5], k[4], k[3], k[2]],
                [k[2], k[7], k[0], k[5], k[6], k[3], k[4], k[1]],
                [k[3], k[6], k[5], k[0], k[7], k[2], k[1], k[4]],
                [k[4], k[5], k[6], k[7], k[0], k[1], k[2], k[3]],
                [k[5], k[4], k[3], k[2], k[1], k[0], k[7], k[6]],
                [k[6], k[3], k[4], k[1], k[2], k[7], k[0], k[5]],
                [k[7], k[2], k[1], k[4], k[3], k[6], k[5], k[0]],
            ]
        )
    )


def _topo_fe(nelx: int, nely: int, X: np.ndarray, penal: float) -> np.ndarray:
    """Half-MBB-beam FE solve. Port of ``FE(nelx, nely, x, penal)``.

    ``X`` is the ``(nely, nelx)`` density matrix; returns the displacement
    vector ``U`` of length ``2*(nelx+1)*(nely+1)``.
    """
    KE = _topo_lk()
    ndof = 2 * (nelx + 1) * (nely + 1)
    K = np.zeros((ndof, ndof))
    F = np.zeros(ndof)
    U = np.zeros(ndof)
    for elx in range(1, nelx + 1):
        for ely in range(1, nely + 1):
            n1 = (nely + 1) * (elx - 1) + ely
            n2 = (nely + 1) * elx + ely
            edof = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
            K[np.ix_(edof, edof)] += X[ely - 1, elx - 1] ** penal * KE
    F[-1] = -10000
    fixeddofs = np.arange(2 * (nely + 1))
    freedofs = np.setdiff1d(np.arange(ndof), fixeddofs)
    U[freedofs] = np.linalg.solve(K[np.ix_(freedofs, freedofs)], F[freedofs])
    U[fixeddofs] = 0
    return U


def _topo_check(nelx: int, nely: int, rmin: float, X: np.ndarray, dc: np.ndarray) -> np.ndarray:
    """Mesh-independency filter of the sensitivities. Port of ``check(...)``."""
    dcn = np.zeros((nely, nelx))
    for i in range(1, nelx + 1):
        for j in range(1, nely + 1):
            total = 0.0
            for k in range(max(i - int(np.floor(rmin)), 1), min(i + int(np.floor(rmin)), nelx) + 1):
                for m in range(max(j - int(np.floor(rmin)), 1), min(j + int(np.floor(rmin)), nely) + 1):
                    fac = rmin - np.sqrt((i - k) ** 2 + (j - m) ** 2)
                    total += max(0.0, fac)
                    dcn[j - 1, i - 1] += max(0.0, fac) * X[m - 1, k - 1] * dc[m - 1, k - 1]
            dcn[j - 1, i - 1] = dcn[j - 1, i - 1] / (X[j - 1, i - 1] * total)
    return dcn


@define(name=RC_META[33][0], bounds=np.array([(0.001, 1.0)] * 30), n_dims=30, n_cons=30, n_ineq_cons=30, f_global=F_GLOBAL[33])
class TopologyOptimizationProblem(Engineer):
    """Topology optimization (half MBB beam, 3x10 Q4 mesh). [x1, ..., x30].

    The objective is the compliance ``c``; the "constraints" are the filtered
    sensitivity vector ``dc(1:end)`` exactly as the official evaluator returns
    it (this makes the benchmark strongly penalized away from the reported
    optimum — that is the published formulation).
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the compliance objective for the density vector."""
        x = _as_float(x)
        X = x.reshape((_TOPO_NELX, _TOPO_NELY)).T
        with np.errstate(all="ignore"):
            U = _topo_fe(_TOPO_NELX, _TOPO_NELY, X, _TOPO_PENAL)
            KE = _topo_lk()
        c = 0.0
        for elx in range(1, _TOPO_NELX + 1):
            for ely in range(1, _TOPO_NELY + 1):
                n1 = (_TOPO_NELY + 1) * (elx - 1) + ely
                n2 = (_TOPO_NELY + 1) * elx + ely
                idx = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
                Ue = U[idx]
                c += X[ely - 1, elx - 1] ** _TOPO_PENAL * (Ue @ KE @ Ue)
        return np.array([c])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the filtered sensitivity vector returned as g by the evaluator."""
        x = _as_float(x)
        X = x.reshape((_TOPO_NELX, _TOPO_NELY)).T
        U = _topo_fe(_TOPO_NELX, _TOPO_NELY, X, _TOPO_PENAL)
        KE = _topo_lk()
        dc = np.zeros((_TOPO_NELY, _TOPO_NELX))
        for elx in range(1, _TOPO_NELX + 1):
            for ely in range(1, _TOPO_NELY + 1):
                n1 = (_TOPO_NELY + 1) * (elx - 1) + ely
                n2 = (_TOPO_NELY + 1) * elx + ely
                idx = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
                Ue = U[idx]
                dc[ely - 1, elx - 1] = -_TOPO_PENAL * X[ely - 1, elx - 1] ** (_TOPO_PENAL - 1) * (Ue @ KE @ Ue)
        dcn = _topo_check(_TOPO_NELX, _TOPO_NELY, 1.5, X, dc)
        return np.asarray(dcn, dtype=float).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
