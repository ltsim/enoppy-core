"""Power electronics problems from the RWCO 2020 test suite.

Ported from the official MATLAB code of Kumar et al. (2020):

    Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S.
    *A test-suite of non-convex constrained optimization problems from the
    real-world and some baseline results.* Swarm and Evolutionary Computation,
    56, 100693. DOI: 10.1016/j.swevo.2020.100693

Source: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(``cec20_func.m`` blocks ``prob_k == 45`` ... ``prob_k == 50``, RC45-RC50).

All six problems minimize the weighted harmonic distortion of a synchronous
optimal pulse-width-modulated (SOPWM) staircase inverter. They share the same
harmonic orders ``k``, the same switching-angle bounds ``[0, 90]`` degrees, and
the same monotonicity constraints; they differ only in the sign pattern ``s``
of the switching angles, the modulation index ``m``, the objective scaling, and
the right-hand side of the fundamental-frequency equality constraint.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

from enoppy.engineer import Engineer

from ._common import F_GLOBAL, equality_as_inequality

#: Odd harmonic orders (multiples of 3 excluded) used by every SOPWM problem.
_ORDERS = np.array([5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, 55, 59, 61, 65, 67, 71, 73, 77, 79, 83, 85, 91, 95, 97], dtype=float)

#: Pre-normalized weight vector ``1 / k**4 / sum(1 / k**4)``, so the objective is
#: ``scale * sqrt(sum_j w_j * (sum_l s_l cos(k_j x_l))**2)`` exactly as in MATLAB.
_WEIGHTS = (1.0 / _ORDERS**4) / float(np.sum(1.0 / _ORDERS**4))

#: Sign pattern for RC45: MATLAB ``(-ones(1,25)).^(2:26)`` -> alternating +1/-1.
_SIGNS_THREE_LEVEL = np.tile([1.0, -1.0], 13)[:25]


def _sopwm_objective(x: np.ndarray, signs: np.ndarray, scale: float) -> float:
    """Evaluate the SOPWM weighted-harmonic-distortion objective.

    Mirrors the triple loop of ``cec20_func.m``:

    ``f = scale * sqrt( sum_j (sum_l s_l cos(k_j x_l pi/180))**2 / k_j**4 ) / sqrt( sum_j 1/k_j**4 )``

    Parameters
    ----------
    x : np.ndarray
        Switching angles in degrees, one per dimension.
    signs : np.ndarray
        Sign pattern ``s`` of the switching angles.
    scale : float
        Objective prefactor (1, 1/2, ..., 1/6 depending on the level count).

    Returns
    -------
    float
        The objective value.
    """
    series = np.cos((np.pi / 180.0) * np.outer(_ORDERS, np.asarray(x, dtype=float))) @ signs
    return float(scale * np.sqrt(np.sum(_WEIGHTS * series**2)))


def _sopwm_equality(x: np.ndarray, signs: np.ndarray, rhs: float) -> float:
    """Evaluate the fundamental-harmonic equality ``sum(s .* cos(x*pi/180)) - rhs``.

    Parameters
    ----------
    x : np.ndarray
        Switching angles in degrees.
    signs : np.ndarray
        Sign pattern ``s`` of the switching angles.
    rhs : float
        Right-hand side ``level_count * m`` from the MATLAB code.

    Returns
    -------
    float
        Raw equality-constraint value ``h(x)``.
    """
    return float(np.dot(signs, np.cos((np.pi / 180.0) * np.asarray(x, dtype=float)))) - rhs


class _SOPWMInverterProblem(Engineer):
    """Shared base for the six SOPWM inverter problems (RC45-RC50).

    Subclasses fix the dimensionality, the sign pattern ``s``, the objective
    ``scale``, and the equality right-hand side ``levels * m``.
    """

    name = "SOPWM inverter"
    dims = 25
    signs = _SIGNS_THREE_LEVEL
    scale = 1.0
    eq_rhs = 0.32

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        n_dims: int | None = None,
        n_objs: int = 1,
        n_cons: int = 0,
        n_eq_cons: int = -1,
        n_ineq_cons: int = -1,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize the SOPWM problem with its bounds and constraint counts."""
        super().__init__(
            n_dims=(self.dims),
            n_objs=1,
            n_cons=(self.dims),
            n_eq_cons=1,
            n_ineq_cons=(self.dims - 1),
            bounds=(np.array([(0.0, 90.0)] * self.dims)),
            epsilon=1e-4,
            f_penalty=f_penalty,
        )
        self.f_global = None

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the weighted total harmonic distortion of the switched waveform.

        Parameters
        ----------
        x : np.ndarray
            Switching angles in degrees.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([_sopwm_objective(x, self.signs, self.scale)])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the strictly decreasing switching-angle constraints ``x_i - x_{i+1} + 1e-6``.

        Parameters
        ----------
        x : np.ndarray
            Switching angles in degrees.

        Returns
        -------
        np.ndarray
            ``D - 1`` inequality values, feasible when ``<= 0``.
        """
        x = np.asarray(x, dtype=float)
        return np.asarray(x[:-1] - x[1:] + 1e-6, dtype=float)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw fundamental-frequency equality constraint ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Switching angles in degrees.

        Returns
        -------
        np.ndarray
            Single-element equality vector ``sum(s .* cos(x*pi/180)) - levels*m``.
        """
        return np.array([_sopwm_equality(x, self.signs, self.eq_rhs)])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Switching angles in degrees.

        Returns
        -------
        np.ndarray
            Concatenation of the ``D - 1`` inequalities and one folded equality.
        """
        return np.concatenate([self.get_ineq_cons(x), equality_as_inequality(self.get_eq_cons(x), self.epsilon)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate angle vector.

        Parameters
        ----------
        x : np.ndarray
            Switching angles in degrees.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class SOPWMThreeLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for a 3-level inverter (RC45)."""

    name = "SOPWM for 3-Level Inverters"
    dims = 25
    signs = _SIGNS_THREE_LEVEL
    scale = 1.0
    eq_rhs = 0.32  # 1 * m, m = 0.32

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC45 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[45]


class SOPWMFiveLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for a 5-level inverter (RC46)."""

    name = "SOPWM for 5-Level Inverters"
    dims = 25
    signs = np.array([1, -1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1], dtype=float)
    scale = 0.5
    eq_rhs = 2 * 0.32

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC46 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[46]


class SOPWMSevenLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for a 7-level inverter (RC47)."""

    name = "SOPWM for 7-Level Inverters"
    dims = 25
    signs = np.array([1, -1, 1, 1, 1, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1], dtype=float)
    scale = 1.0 / 3.0
    eq_rhs = 3 * 0.36

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC47 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[47]


class SOPWMNineLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for a 9-level inverter (RC48)."""

    name = "SOPWM for 9-Level Inverters"
    dims = 30
    signs = np.array([1, 1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, 1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, 1, 1, 1, -1, 1], dtype=float)
    scale = 1.0 / 4.0
    eq_rhs = 4 * 0.32

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC48 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[48]


class SOPWMElevenLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for an 11-level inverter (RC49)."""

    name = "SOPWM for 11-Level Inverters"
    dims = 30
    signs = np.array([1, -1, 1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 1, -1, -1, -1, 1, 1, 1, 1, -1, 1, 1, -1, -1, 1, -1, -1], dtype=float)
    scale = 1.0 / 5.0
    eq_rhs = 5 * 0.3333

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC49 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[49]


class SOPWMTirteenLevelInverterProblem(_SOPWMInverterProblem):
    """Synchronous optimal PWM for a 13-level inverter (RC50)."""

    name = "SOPWM for 13-Level Inverters"
    dims = 30
    signs = np.array([1, 1, 1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, -1, -1, 1, -1, 1], dtype=float)
    scale = 1.0 / 6.0
    eq_rhs = 6 * 0.32

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC50 and set its published best-known objective value."""
        super().__init__(epsilon=1e-4, f_penalty=f_penalty)
        self.f_global = F_GLOBAL[50]
