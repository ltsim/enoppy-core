"""Livestock feed ration optimization problems from the RWCO 2020 test suite.

Ported from the official MATLAB code of Kumar et al. (2020):

    Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S.
    *A test-suite of non-convex constrained optimization problems from the
    real-world and some baseline results.* Swarm and Evolutionary Computation,
    56, 100693. DOI: 10.1016/j.swevo.2020.100693

Source: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(``cec20_func.m`` blocks ``prob_k == 51`` ... ``prob_k == 57``, RC51-RC57).

Each problem minimizes the cost ``x . P[0]`` of a feed ration subject to
nutrient limits taken from the official input tables ``FunctionRM_feed.txt``
(beef cattle, RC51-RC54) and ``FunctionRM_dairy.txt`` (dairy cattle,
RC55-RC57). The beef cases share 14 inequalities plus one equality; the dairy
cases are pure equality systems with a single zero inequality returned by the
MATLAB evaluator.
"""

from __future__ import annotations

import functools
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

from enoppy.engineer import Engineer

from ._common import F_GLOBAL, equality_as_inequality, load_data


@functools.cache
def _feed_table() -> np.ndarray:
    """Load the beef-cattle nutrient table (MATLAB rows 1-7 -> Python rows 0-6).

    Returns
    -------
    np.ndarray
        Array of shape ``(7, 59)`` from ``FunctionRM_feed.txt``.
    """
    return load_data("FunctionRM_feed.txt")


@functools.cache
def _dairy_table() -> np.ndarray:
    """Load the dairy-cattle nutrient table (14 rows x 64 ingredients).

    Returns
    -------
    np.ndarray
        Array of shape ``(14, 64)`` from ``FunctionRM_dairy.txt``.
    """
    return load_data("FunctionRM_dairy.txt")


def _beef_constraints(x: np.ndarray, case: int) -> tuple[np.ndarray, np.ndarray]:
    """Evaluate the beef-cattle ration constraints for one case.

    Reproduces the 14 inequalities and 1 equality of ``prob_k == 51..54`` in
    ``cec20_func.m``, where ``P`` is the transposed nutrient table and the
    MATLAB rows ``P(2,:)..P(7,:)`` map to Python rows ``1..6``.

    Parameters
    ----------
    x : np.ndarray
        Ingredient amounts, length 59.
    case : int
        Beef case index, 1-4.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        ``(g, h)`` with 14 inequality values (feasible when ``<= 0``) and the
        raw equality value.
    """
    p = _feed_table()
    x = np.asarray(x, dtype=float)
    total = float(np.sum(x))
    nd = float(x[:17].sum()) / total  # fraction of forages (ingredients 1-17)
    digestible = float(x @ p[2]) / total  # digestible energy fraction (P row 3)
    tdp = x @ p[4]  # total digestible nutrients (P row 5)
    ca = x @ p[3]  # calcium (P row 4)
    p_content = x @ p[5]  # phosphorus (P row 6)
    dr = x @ p[6]  # dry matter intake? (P row 7)
    grain = float(x[33:].sum())  # ingredients 34-59

    if case == 1:
        lim = (1.090, 2.170, 4.870, 5.200, 0.043, 0.086, 0.023, 0.046, 0.295, 0.36, 0.3, 0.4712, 9.2, 11.5, 6.9)
    elif case == 2:
        lim = (1.280, 2.560, 7.300, 7.810, 0.005, 0.094, 0.031, 0.062, 0.2, 0.24, 0.3, 0.4, 9.8, 16.4, 9.8)
    elif case == 3:
        lim = (1.170, 2.340, 6.940, 7.430, 0.038, 0.076, 0.034, 0.068, 0.085, 0.111, 0.25, 0.4, 11.6, 14.5, 8.7)
    elif case == 4:
        lim = (0.56, 1.12, 3.23, 3.46, 0.018, 0.036, 0.0116, 0.040, 0.25, 0.9, 0.3, 0.4384, 7.470, 9.340, 5.6)
    else:
        msg = f"Unknown beef case: {case}"
        raise ValueError(msg)

    (tdp_lo, tdp_hi, ca_lo, ca_hi, p_lo, p_hi, dr_lo, dr_hi, nd_lo, nd_hi, de_lo, de_hi, grain_lo, grain_hi, eq_rhs) = lim

    g = np.array(
        [
            -tdp + tdp_lo,
            tdp - tdp_hi,
            -ca + ca_lo,
            ca - ca_hi,
            -p_content + p_lo,
            p_content - p_hi,
            -dr + dr_lo,
            dr - dr_hi,
            -nd + nd_lo,
            nd - nd_hi,
            -digestible + de_lo,
            digestible - de_hi,
            -grain + grain_lo,
            grain - grain_hi,
        ]
    )
    h = np.array([float(x @ p[1]) - eq_rhs])  # net energy for maintenance (P row 2)
    return g, h


def _dairy_constraints(x: np.ndarray, case: int) -> np.ndarray:
    """Evaluate the dairy-cattle ration equality constraints for one case.

    Reproduces the six equalities of ``prob_k == 55..57`` in ``cec20_func.m``,
    including the sixth which sums MATLAB rows ``P(2:11,:)`` (Python rows
    ``1..10``) columnwise.

    Parameters
    ----------
    x : np.ndarray
        Ingredient amounts, length 64.
    case : int
        Dairy case index, 1-3.

    Returns
    -------
    np.ndarray
        Six raw equality-constraint values.
    """
    p = _dairy_table()
    x = np.asarray(x, dtype=float)
    if case == 1:
        rhs = (25.67, 0.0218, 0.062, 0.034, 0.021, 0.999)
    elif case == 2:
        rhs = (65.24, 0.066, 0.159, 0.103, 0.052, 2.644)
    elif case == 3:
        rhs = (30.05, 0.0259, 0.077, 0.096, 0.025, 1.214)
    else:
        msg = f"Unknown dairy case: {case}"
        raise ValueError(msg)
    blend = p[1:11].sum(axis=0)
    return np.array(
        [
            float(x @ p[11]) - rhs[0],
            float(x @ p[1]) - rhs[1],
            float(x @ p[2]) - rhs[2],
            float(x @ p[12]) - rhs[3],
            float(x @ p[13]) - rhs[4],
            float(x @ blend) - rhs[5],
        ]
    )


class _LivestockFeedRationProblem(Engineer):
    """Shared base for the seven livestock feed ration problems (RC51-RC57).

    Subclasses fix the ingredient count, the data table, and the constraint
    layout (beef: 14 inequalities + 1 equality; dairy: 6 equalities and the
    single all-zero inequality the MATLAB evaluator returns).
    """

    name = "Livestock Feed Ration Optimization"
    dims = 59
    rc = 51
    beef = True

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
        """Initialize the ration problem with bounds ``[0, 10]`` per ingredient."""
        super().__init__(
            n_dims=(self.dims),
            n_objs=1,
            n_cons=(15 if self.beef else 7),
            n_eq_cons=(1 if self.beef else 6),
            n_ineq_cons=(14 if self.beef else 1),
            bounds=(np.array([(0.0, 10.0)] * self.dims)),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[self.rc]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the ration cost ``sum(x .* price_row)``.

        Parameters
        ----------
        x : np.ndarray
            Ingredient amounts.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        table = _feed_table() if self.beef else _dairy_table()
        return np.array([float(np.asarray(x, dtype=float) @ table[0])])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the inequality constraints in the ``g(x) <= 0`` convention.

        For the beef cases these are the 14 nutrient-range constraints; the
        dairy cases have none, so the MATLAB placeholder zero is returned.

        Parameters
        ----------
        x : np.ndarray
            Ingredient amounts.

        Returns
        -------
        np.ndarray
            14 values (beef) or a single zero (dairy).
        """
        if self.beef:
            return _beef_constraints(x, self.rc - 50)[0]
        return np.zeros(1)

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw equality constraints ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Ingredient amounts.

        Returns
        -------
        np.ndarray
            One value (beef) or six values (dairy).
        """
        if self.beef:
            return _beef_constraints(x, self.rc - 50)[1]
        return _dairy_constraints(x, self.rc - 54)

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Ingredient amounts.

        Returns
        -------
        np.ndarray
            Concatenation of the inequalities and folded equalities.
        """
        return np.concatenate([self.get_ineq_cons(x), equality_as_inequality(self.get_eq_cons(x), self.epsilon)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate ration.

        Parameters
        ----------
        x : np.ndarray
            Ingredient amounts.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class LivestockFeedRationBeefCattleCase1Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for beef cattle, case 1 (RC51)."""

    name = "Livestock Feed Ration - Beef Cattle (case 1)"
    dims = 59
    rc = 51
    beef = True


class LivestockFeedRationBeefCattleCase2Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for beef cattle, case 2 (RC52)."""

    name = "Livestock Feed Ration - Beef Cattle (case 2)"
    dims = 59
    rc = 52
    beef = True


class LivestockFeedRationBeefCattleCase3Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for beef cattle, case 3 (RC53)."""

    name = "Livestock Feed Ration - Beef Cattle (case 3)"
    dims = 59
    rc = 53
    beef = True


class LivestockFeedRationBeefCattleCase4Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for beef cattle, case 4 (RC54)."""

    name = "Livestock Feed Ration - Beef Cattle (case 4)"
    dims = 59
    rc = 54
    beef = True


class LivestockFeedRationDairyCattleCase1Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for dairy cattle, case 1 (RC55)."""

    name = "Livestock Feed Ration - Dairy Cattle (case 1)"
    dims = 64
    rc = 55
    beef = False


class LivestockFeedRationDairyCattleCase2Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for dairy cattle, case 2 (RC56)."""

    name = "Livestock Feed Ration - Dairy Cattle (case 2)"
    dims = 64
    rc = 56
    beef = False


class LivestockFeedRationDairyCattleCase3Problem(_LivestockFeedRationProblem):
    """Livestock feed ration optimization for dairy cattle, case 3 (RC57)."""

    name = "Livestock Feed Ration - Dairy Cattle (case 3)"
    dims = 64
    rc = 57
    beef = False
