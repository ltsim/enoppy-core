"""Industrial chemical process problems from the RWCO 2020 test suite.

Ported from the official MATLAB code of Kumar et al. (2020):

    Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S.
    *A test-suite of non-convex constrained optimization problems from the
    real-world and some baseline results.* Swarm and Evolutionary Computation,
    56, 100693. DOI: 10.1016/j.swevo.2020.100693

Source: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(``cec20_func.m`` blocks ``prob_k == 1`` ... ``prob_k == 7``, RC01-RC07; bounds
from ``Cal_par.m``).

Seven heat-and-mass exchange, pooling and separation formulations. RC01-RC02
and RC06-RC07 are equality-only networks whose masses and compositions couple
through logarithmic mean-temperature-difference balances; RC03 is a pure
inequality LP-like operation problem; RC04 and RC05 mix equalities with
inequalities. None of the seven has integer variables, so no ``amend_position``
override is needed here.

Note: the official evaluator numbers RC06 as the Blending-Pooling-Separation
problem (D = 38) and RC07 as the Propane, Isobutane, n-Butane Nonsharp
Separation (D = 48); this module follows the official numbering, which is the
reverse of the legacy enoppy file order.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

from enoppy.engineer import Engineer

from ._common import F_GLOBAL, RC_META, equality_as_inequality


class HeatExchangerNetworkDesignCase1Problem(Engineer):
    """Heat Exchanger Network Design case 1 (RC01), nine continuous variables.

    Minimizes ``35*x1**0.6 + 35*x2**0.6`` subject to eight equalities that link
    exchanger areas and duties through energy balances and log-mean
    temperature differences.
    """

    name = "Heat Exchanger Network Design (case 1)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC01 with D=9, eight equalities and bounds from Cal_par."""
        super().__init__(
            n_dims=9,
            n_objs=1,
            n_cons=(RC_META[1][2]),
            n_eq_cons=8,
            n_ineq_cons=0,
            bounds=np.array([(0.0, 10.0), (0.0, 200.0), (0.0, 100.0), (0.0, 200.0), (1000.0, 2000000.0), (0.0, 600.0), (100.0, 600.0), (100.0, 600.0), (100.0, 900.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[1]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the exchanger-area cost ``35*x1**0.6 + 35*x2**0.6``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([35.0 * x[0] ** 0.6 + 35.0 * x[1] ** 0.6])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw eight equality constraints ``h(x)`` of the network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Eight raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = 200.0 * x[0] * x[3] - x[2]
        hx[1] = 200.0 * x[1] * x[5] - x[4]
        hx[2] = x[2] - 10000.0 * (x[6] - 100.0)
        hx[3] = x[4] - 10000.0 * (300.0 - x[6])
        hx[4] = x[2] - 10000.0 * (600.0 - x[7])
        hx[5] = x[4] - 10000.0 * (900.0 - x[8])
        hx[6] = x[3] * np.log(abs(x[7] - 100.0) + 1e-8) - x[3] * np.log((600.0 - x[6]) + 1e-8) - x[7] + x[6] + 500.0
        hx[7] = x[5] * np.log(abs(x[8] - x[6]) + 1e-8) - x[5] * np.log(600.0) - x[8] + x[6] + 600.0
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Eight folded constraint values.
        """
        return equality_as_inequality(self.get_eq_cons(x), self.epsilon)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate heat-exchanger network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class HeatExchangerNetworkDesignCase2Problem(Engineer):
    """Heat Exchanger Network Design case 2 (RC02), eleven continuous variables.

    Minimizes the sum of three area-cost terms subject to six duty-balance and
    three log-mean-temperature-difference equalities.
    """

    name = "Heat Exchanger Network Design (case 2)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC02 with D=11, nine equalities and bounds from Cal_par."""
        super().__init__(
            n_dims=11,
            n_objs=1,
            n_cons=(RC_META[2][2]),
            n_eq_cons=9,
            n_ineq_cons=0,
            bounds=np.array(
                [
                    (10**4, 0.819 * 10**6),
                    (10**4, 1.131 * 10**6),
                    (10**4, 2.05 * 10**6),
                    (0.0, 0.05074),
                    (0.0, 0.05074),
                    (0.0, 0.05074),
                    (100.0, 200.0),
                    (100.0, 300.0),
                    (100.0, 300.0),
                    (100.0, 300.0),
                    (100.0, 400.0),
                ]
            ),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[2]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the three-term area cost of the exchanger network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([(x[0] / (120.0 * x[3])) ** 0.6 + (x[1] / (80.0 * x[4])) ** 0.6 + (x[2] / (40.0 * x[5])) ** 0.6])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw nine equality constraints ``h(x)`` of the network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Nine raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] - 1e4 * (x[6] - 100.0)
        hx[1] = x[1] - 1e4 * (x[7] - x[6])
        hx[2] = x[2] - 1e4 * (500.0 - x[7])
        hx[3] = x[0] - 1e4 * (300.0 - x[8])
        hx[4] = x[1] - 1e4 * (400.0 - x[9])
        hx[5] = x[2] - 1e4 * (600.0 - x[10])
        hx[6] = x[3] * np.log(abs(x[8] - 100.0) + 1e-8) - x[3] * np.log(300.0 - x[6] + 1e-8) - x[8] - x[6] + 400.0
        hx[7] = x[4] * np.log(abs(x[9] - x[6]) + 1e-8) - x[4] * np.log(abs(400.0 - x[7]) + 1e-8) - x[9] + x[6] - x[7] + 400.0
        hx[8] = x[5] * np.log(abs(x[10] - x[7]) + 1e-8) - x[5] * np.log(100.0) - x[10] + x[7] + 100.0
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Nine folded constraint values.
        """
        return equality_as_inequality(self.get_eq_cons(x), self.epsilon)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate heat-exchanger network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 11.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class OptimalOperationAlkylationUnitProblem(Engineer):
    """Optimal Operation of an Alkylation Unit (RC03), seven continuous variables.

    Maximizing profit equals minimizing the negative-profit objective; fourteen
    nonlinear inequalities model reaction yield, octane, and recycle balances.
    """

    name = "Optimal Operation of Alkylation Unit"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC03 with D=7, fourteen inequalities and bounds from Cal_par."""
        super().__init__(
            n_dims=7,
            n_objs=1,
            n_cons=(RC_META[3][2]),
            n_eq_cons=0,
            n_ineq_cons=14,
            bounds=np.array([(1000.0, 2000.0), (0.0, 100.0), (2000.0, 4000.0), (0.0, 100.0), (0.0, 100.0), (0.0, 20.0), (0.0, 200.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[3]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the negated operating profit of the alkylation unit.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = -1.715 * x[0] - 0.035 * x[0] * x[5] - 4.0565 * x[2] - 10.0 * x[1] + 0.063 * x[2] * x[4]
        return np.array([f1])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the fourteen process inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Fourteen inequality values.
        """
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = 0.0059553571 * x[5] ** 2 * x[0] + 0.88392857 * x[2] - 0.1175625 * x[5] * x[0] - x[0]
        gx[1] = 1.1088 * x[0] + 0.1303533 * x[0] * x[5] - 0.0066033 * x[0] * x[5] ** 2 - x[2]
        gx[2] = 6.66173269 * x[5] ** 2 + 172.39878 * x[4] - 56.596669 * x[3] - 191.20592 * x[5] - 10000.0
        gx[3] = 1.08702 * x[5] + 0.32175 * x[3] - 0.03762 * x[5] ** 2 - x[4] + 56.85075
        gx[4] = 0.006198 * x[6] * x[3] * x[2] + 2462.3121 * x[1] - 25.125634 * x[1] * x[3] - x[2] * x[3]
        gx[5] = 161.18996 * x[2] * x[3] + 5000.0 * x[1] * x[3] - 489510.0 * x[1] - x[2] * x[3] * x[6]
        gx[6] = 0.33 * x[6] - x[4] + 44.333333
        gx[7] = 0.022556 * x[4] - 0.007595 * x[6] - 1.0
        gx[8] = 0.00061 * x[2] - 0.0005 * x[0] - 1.0
        gx[9] = 0.819672 * x[0] - x[2] + 0.819672
        gx[10] = 24500.0 * x[1] - 250.0 * x[1] * x[3] - x[2] * x[3]
        gx[11] = 1020.4082 * x[3] * x[1] + 1.2244898 * x[2] * x[3] - 100000.0 * x[1]
        gx[12] = 6.25 * x[0] * x[5] + 6.25 * x[0] - 7.625 * x[2] - 100000.0
        gx[13] = 1.22 * x[2] - x[5] * x[0] - x[0] + 1.0
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Fourteen inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate operating point.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class ReactorNetworkDesignProblem(Engineer):
    """Reactor Network Design (RC04), six continuous variables.

    Maximizes the exit concentration ``x4`` (as ``f = -x4``) of a two-CSTR
    series-parallel network subject to four mass-balance equalities and one
    total-volume inequality.
    """

    name = "Reactor Network Design"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC04 with D=6, four equalities, one inequality, Cal_par bounds."""
        self.k1 = 0.09755988
        self.k2 = 0.99 * self.k1
        self.k3 = 0.0391908
        self.k4 = 0.9 * self.k3
        super().__init__(
            n_dims=6,
            n_objs=1,
            n_cons=(RC_META[4][2]),
            n_eq_cons=4,
            n_ineq_cons=1,
            bounds=np.array([(0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (1e-05, 16.0), (1e-05, 16.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[4]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the negated outlet concentration ``-x4``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([-x[3]])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw four steady-state mass-balance equalities ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Four raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + self.k1 * x[1] * x[4] - 1.0
        hx[1] = x[1] - x[0] + self.k2 * x[1] * x[5]
        hx[2] = x[2] + x[0] + self.k3 * x[2] * x[4] - 1.0
        hx[3] = x[3] - x[2] + x[1] - x[0] + self.k4 * x[3] * x[5]
        return hx

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the reactor-volume inequality ``sqrt(x5) + sqrt(x6) - 4``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Single inequality value, feasible when ``<= 0``.
        """
        return np.array([np.sqrt(x[4]) + np.sqrt(x[5]) - 4.0])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Concatenation of four folded equalities and one inequality.
        """
        return np.concatenate([equality_as_inequality(self.get_eq_cons(x), self.epsilon), self.get_ineq_cons(x)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate reactor network.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 6.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class HaverlyPoolingProblem(Engineer):
    """Haverly's Pooling Problem (RC05), nine continuous variables.

    The classic nonconvex pooling formulation: maximize net product value
    (written as a negated minimum) under four material balances and two
    quality-blending inequalities.
    """

    name = "Haverly's Pooling Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC05 with D=9, four equalities, two inequalities, Cal_par bounds."""
        super().__init__(
            n_dims=9,
            n_objs=1,
            n_cons=(RC_META[5][2]),
            n_eq_cons=4,
            n_ineq_cons=2,
            bounds=np.array([(0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (0.0, 200.0), (0.0, 100.0), (0.0, 200.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[5]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the negated pool revenue (maximum turns into a minimum).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = -(9.0 * x[0] + 15.0 * x[1] - 6.0 * x[2] - 16.0 * x[3] - 10.0 * (x[4] + x[5]))
        return np.array([f1])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw four material-balance equalities ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Four raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[6] + x[7] - x[2] - x[3]
        hx[1] = x[0] - x[6] - x[4]
        hx[2] = x[1] - x[7] - x[5]
        hx[3] = x[8] * x[6] + x[8] * x[7] - 3.0 * x[2] - x[3]
        return hx

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the two quality-blending inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Two inequality values.
        """
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[8] * x[6] + 2.0 * x[4] - 2.5 * x[0]
        gx[1] = x[8] * x[7] + 2.0 * x[5] - 1.5 * x[1]
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Concatenation of four folded equalities and two inequalities.
        """
        return np.concatenate([equality_as_inequality(self.get_eq_cons(x), self.epsilon), self.get_ineq_cons(x)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate pooling plan.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 9.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class BlendingPoolingSeparationProblem(Engineer):
    """Blending-Pooling-Separation problem (RC06), thirty-eight continuous variables.

    Minimizes blend cost ``0.9979 + 0.00432*x5 + 0.01517*x13`` subject to
    thirty-two equalities covering feed splits, component balances, and
    fraction-sum closure (several forced-zero composition variables).
    """

    name = "Blending-Pooling-Separation Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC06 with D=38, thirty-two equalities and Cal_par bounds."""
        ub = [90, 150, 90, 150, 90, 90, 150, 90, 90, 90, 150, 150, 90, 90, 150, 90, 150, 90, 150, 90, 1, 1.2, 1, 1, 1, 0.5, 1, 1, 0.5, 0.5, 0.5, 1.2, 0.5, 1.2, 1.2, 0.5, 1.2, 1.2]
        super().__init__(
            n_dims=38, n_objs=1, n_cons=(RC_META[6][2]), n_eq_cons=32, n_ineq_cons=0, bounds=np.array([(0.0, float(hi)) for hi in ub]), epsilon=10 ** (-4), f_penalty=f_penalty
        )
        self.f_global = F_GLOBAL[6]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the blend cost ``0.9979 + 0.00432*x5 + 0.01517*x13``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([0.9979 + 0.00432 * x[4] + 0.01517 * x[12]])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw thirty-two balance and closure equalities ``h(x)``.

        Follows the official ``prob_k == 6`` block of ``cec20_func.m``, where
        ``h(:,k)`` maps to Python index ``k - 1`` and every ``x(:,i)`` maps to
        ``x[i - 1]``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Thirty-two raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + x[1] + x[2] + x[3] - 300.0
        hx[1] = x[5] - x[6] - x[7]
        hx[2] = x[8] - x[9] - x[10] - x[11]
        hx[3] = x[13] - x[14] - x[15] - x[16]
        hx[4] = x[17] - x[18] - x[19]
        hx[5] = x[4] * x[20] - x[5] * x[21] - x[8] * x[22]
        hx[6] = x[4] * x[23] - x[5] * x[24] - x[8] * x[25]
        hx[7] = x[4] * x[26] - x[5] * x[27] - x[8] * x[28]
        hx[8] = x[12] * x[29] - x[13] * x[30] - x[17] * x[31]
        hx[9] = x[12] * x[32] - x[13] * x[33] - x[17] * x[34]
        hx[10] = x[12] * x[35] - x[13] * x[36] - x[17] * x[37]
        hx[11] = x[0] / 3.0 + x[14] * x[30] - x[4] * x[20]
        hx[12] = x[0] / 3.0 + x[14] * x[33] - x[4] * x[23]
        hx[13] = x[0] / 3.0 + x[14] * x[36] - x[4] * x[26]
        hx[14] = x[1] / 3.0 + x[9] * x[22] - x[12] * x[29]
        hx[15] = x[1] / 3.0 + x[9] * x[25] - x[12] * x[32]
        hx[16] = x[1] / 3.0 + x[9] * x[28] - x[12] * x[35]
        hx[17] = x[2] / 3.0 + x[6] * x[21] + x[10] * x[22] + x[15] * x[30] + x[18] * x[31] - 30.0
        hx[18] = x[2] / 3.0 + x[6] * x[24] + x[10] * x[25] + x[15] * x[33] + x[18] * x[34] - 50.0
        hx[19] = x[2] / 3.0 + x[6] * x[27] + x[10] * x[28] + x[15] * x[36] + x[18] * x[37] - 30.0
        hx[20] = x[20] + x[23] + x[26] - 1.0
        hx[21] = x[21] + x[24] + x[27] - 1.0
        hx[22] = x[22] + x[25] + x[28] - 1.0
        hx[23] = x[29] + x[32] + x[35] - 1.0
        hx[24] = x[30] + x[33] + x[36] - 1.0
        hx[25] = x[31] + x[34] + x[37] - 1.0
        hx[26] = x[24]
        hx[27] = x[27]
        hx[28] = x[22]
        hx[29] = x[36]
        hx[30] = x[31]
        hx[31] = x[34]
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Thirty-two folded constraint values.
        """
        return equality_as_inequality(self.get_eq_cons(x), self.epsilon)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate blending plan.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 38.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class PropaneIsobutaneNButaneNonsharpSeparationProblem(Engineer):
    """Propane, Isobutane, n-Butane Nonsharp Separation (RC07), forty-eight variables.

    Minimizes a two-column utility cost built from a fitted polynomial in the
    composition variables, subject to thirty-eight stream-balance, splitter,
    and composition-closure equalities.
    """

    name = "Propane, Isobutane, n-Butane Nonsharp Separation"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC07 with D=48, thirty-eight equalities and Cal_par bounds."""
        lb = np.zeros(48)
        ub = np.ones(48)
        lb[[23, 25, 27, 30]] = 0.849999
        ub[3] = 140.0
        ub[[24, 26, 31, 34, 36, 28]] = 30.0
        ub[[1, 2, 4, 12, 13, 14]] = 90.0
        ub[[0, 5, 6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 19]] = 35.0
        self.c = np.array([[0.23947, 0.75835], [-0.0139904, -0.0661588], [0.0093514, 0.0338147], [0.0077308, 0.0373349], [-0.0005719, 0.0016371], [0.0042656, 0.0288996]])
        super().__init__(n_dims=48, n_objs=1, n_cons=(RC_META[7][2]), n_eq_cons=38, n_ineq_cons=0, bounds=np.column_stack([lb, ub]), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[7]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the fitted two-column separation cost.

        Mirrors the coefficient matrix ``c`` of the official block: each column
        contributes a constant plus a bilinear expression in the recovery and
        composition variables.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        c = self.c
        f1 = (
            c[0, 0]
            + (c[1, 0] + c[2, 0] * x[23] + c[3, 0] * x[27] + c[4, 0] * x[32] + c[5, 0] * x[33]) * x[4]
            + c[0, 1]
            + (c[1, 1] + c[2, 1] * x[25] + c[3, 1] * x[30] + c[4, 1] * x[37] + c[5, 1] * x[38]) * x[12]
        )
        return np.array([f1])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw thirty-eight stream and composition equalities ``h(x)``.

        Follows the official ``prob_k == 7`` block of ``cec20_func.m``, with
        every ``x(:,i)`` mapped to ``x[i - 1]``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Thirty-eight raw equality values (feasible when ``|h| <= epsilon``).
        """
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[0] + x[1] + x[2] + x[3] - 300.0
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
        hx[21] = x[0] / 3.0 + x[14] * x[44] - x[24]
        hx[22] = x[0] / 3.0 + x[14] * x[21] - x[28]
        hx[23] = x[0] / 3.0 + x[14] * x[47] - x[34]
        hx[24] = x[1] / 3.0 + x[9] * x[40] - x[36]
        hx[25] = x[1] / 3.0 + x[9] * x[22] - x[26]
        hx[26] = x[1] / 3.0 + x[9] * x[43] - x[31]
        hx[27] = x[2] / 3.0 + x[6] * x[20] + x[10] * x[40] + x[15] * x[44] + x[18] * x[45] - 30.0
        hx[28] = x[2] / 3.0 + x[6] * x[41] + x[10] * x[22] + x[15] * x[21] + x[18] * x[46] - 50.0
        hx[29] = x[2] / 3.0 + x[6] * x[42] + x[10] * x[43] + x[15] * x[47] + x[18] * x[29] - 30.0
        hx[30] = x[32] + x[33] + x[35] - 1.0
        hx[31] = x[20] + x[41] + x[42] - 1.0
        hx[32] = x[40] + x[22] + x[43] - 1.0
        hx[33] = x[37] + x[38] + x[39] - 1.0
        hx[34] = x[44] + x[21] + x[47] - 1.0
        hx[35] = x[45] + x[46] + x[29] - 1.0
        hx[36] = x[42]
        hx[37] = x[45]
        return hx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Thirty-eight folded constraint values.
        """
        return equality_as_inequality(self.get_eq_cons(x), self.epsilon)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate separation plan.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 48.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))
