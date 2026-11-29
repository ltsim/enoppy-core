"""Process synthesis and design problems from the RWCO 2020 test suite.

Ported from the official MATLAB code of Kumar et al. (2020):

    Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S.
    *A test-suite of non-convex constrained optimization problems from the
    real-world and some baseline results.* Swarm and Evolutionary Computation,
    56, 100693. DOI: 10.1016/j.swevo.2020.100693

Source: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(``cec20_func.m`` blocks ``prob_k == 8`` ... ``prob_k == 14``, RC08-RC14; bounds
from ``Cal_par.m``).

Seven small synthesis, flowsheeting and plant-design formulations. Six of them
are mixed-integer: the official evaluator rounds specific variables with
MATLAB ``round`` (half away from zero) before computing the objective and the
constraints, so each affected class implements that rounding in
``amend_position`` and applies it inside ``get_objs``/``get_constraint_values``
to match the black-box result for continuous inputs as well.

Known upstream quirks kept intentionally (the competition evaluates what the
code computes):

- RC08: ``x2 = round(x(:,2))`` but Cal_par gives ``x2`` in ``[-0.51, 1.49]``, so
  rounding maps much of the box to ``x2 = 0`` or ``1`` and the published optimum
  ``f* = 2.0`` is only reachable at ``(x1, x2) = (0.5, 1)`` after rounding.
- RC11: the two-reactor equalities force ``z1 + z2 = 10`` through saturating
  conversion curves while ``g3/g4`` cap feed at 20 per active reactor; the
  formulae are reproduced exactly as published.
- RC13: the objective uses ``-0.835689*y1*x3`` where many textbook statements
  write ``+0.835689*y1*x3``; the MATLAB sign wins because the best-known value
  ``f* = 26887`` is only attainable with it (at ``x1 = 17.85``).
- RC14: the capacity constraints are combined per tank (one row of ``S`` per
  product), giving ten inequalities rather than the split thirteen.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

from enoppy.engineer import Engineer

from ._common import F_GLOBAL, RC_META, equality_as_inequality


def _matlab_round(values: np.ndarray | float) -> np.ndarray | float:
    """Round half away from zero, matching MATLAB's scalar ``round``.

    Parameters
    ----------
    values : float or np.ndarray
        Value(s) to round.

    Returns
    -------
    float or np.ndarray
        Rounded value(s), same shape as the input.
    """
    arr = np.asarray(values, dtype=float)
    out = np.sign(arr) * np.floor(np.abs(arr) + 0.5)
    return float(out) if np.ndim(values) == 0 else out


class ProcessSynthesis01Problem(Engineer):
    """Process Synthesis Problem case 1 (RC08), two variables, ``x2`` integer.

    Minimizes ``2*x1 + round(x2)`` under two quadratic/linear inequalities; the
    official evaluator rounds ``x2`` before everything else.
    """

    name = "Process Synthesis Problem (case 1)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC08 with D=2, two inequalities and bounds from Cal_par."""
        super().__init__(
            n_dims=2, n_objs=1, n_cons=(RC_META[8][2]), n_eq_cons=0, n_ineq_cons=2, bounds=np.array([(0.0, 1.6), (-0.51, 1.49)]), epsilon=10 ** (-4), f_penalty=f_penalty
        )
        self.f_global = F_GLOBAL[8]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variable ``x2`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.
        lb : np.ndarray, optional
            Lower bounds (unused; kept for the base-class signature).
        ub : np.ndarray, optional
            Upper bounds (unused; kept for the base-class signature).

        Returns
        -------
        np.ndarray
            Amended copy whose second component is an integer.
        """
        x = np.array(x, dtype=float)
        x[1] = _matlab_round(x[1])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the integer variable internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x2`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the synthesis cost ``2*x1 + x2`` after internal rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        return np.array([2.0 * x[0] + x[1]])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the two inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Two inequality values, computed on the internally rounded ``x2``.
        """
        x = self.get_constraint_values(x)
        g1 = 1.25 - x[0] ** 2 - x[1]
        g2 = x[0] + x[1] - 1.6
        return np.array([g1, g2])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Two inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal integer rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 2.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class ProcessSynthesisAndDesignProblem(Engineer):
    """Process Synthesis and Design Problem (RC09), three variables, ``x3`` integer.

    Minimizes ``-x3 + 2*x1 + x2`` with one exponential equality and one linear
    inequality; ``x3`` is rounded internally by the official evaluator.
    """

    name = "Process Synthesis and Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC09 with D=3, one equality, one inequality, Cal_par bounds."""
        super().__init__(
            n_dims=3,
            n_objs=1,
            n_cons=(RC_META[9][2]),
            n_eq_cons=1,
            n_ineq_cons=1,
            bounds=np.array([(0.5, 1.4), (0.5, 1.4), (-0.51, 1.49)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[9]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variable ``x3`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose third component is an integer.
        """
        x = np.array(x, dtype=float)
        x[2] = _matlab_round(x[2])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the integer variable internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x3`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the design cost ``-x3 + 2*x1 + x2`` after internal rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        return np.array([-x[2] + 2.0 * x[0] + x[1]])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw equality ``x1 - 2*exp(-x2)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single raw equality value (feasible when ``|h| <= epsilon``).
        """
        return np.array([x[0] - 2.0 * np.exp(-x[1])])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the inequality ``-x1 + x2 + x3`` on the internally rounded ``x``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single inequality value, feasible when ``<= 0``.
        """
        x = self.get_constraint_values(x)
        return np.array([-x[0] + x[1] + x[2]])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, the equality folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Concatenation of one folded equality and one inequality.
        """
        return np.concatenate([equality_as_inequality(self.get_eq_cons(x), self.epsilon), self.get_ineq_cons(x)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal integer rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class ProcessFlowSheetingProblem(Engineer):
    """Process Flow Sheeting Problem (RC10), three variables, ``x3`` integer.

    Minimizes ``-0.7*x3 + 5*(x1 - 0.5)**2 + 0.8`` under three inequalities;
    ``x3`` is rounded internally by the official evaluator. Note the official
    Cal_par orders the variables as ``[x1, x2, x3]`` with ``x2`` in the negative
    interval.
    """

    name = "Process Flow Sheeting Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC10 with D=3, three inequalities and bounds from Cal_par."""
        super().__init__(
            n_dims=3,
            n_objs=1,
            n_cons=(RC_META[10][2]),
            n_eq_cons=0,
            n_ineq_cons=3,
            bounds=np.array([(0.2, 1.0), (-2.22554, -1.0), (-0.51, 1.49)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[10]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variable ``x3`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose third component is an integer.
        """
        x = np.array(x, dtype=float)
        x[2] = _matlab_round(x[2])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the integer variable internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x3`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the sheeting cost ``-0.7*x3 + 5*(x1 - 0.5)**2 + 0.8`` after rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        return np.array([-0.7 * x[2] + 5.0 * (x[0] - 0.5) ** 2 + 0.8])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the three inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Three inequality values, computed on the internally rounded ``x3``.
        """
        x = self.get_constraint_values(x)
        g1 = -np.exp(x[0] - 0.2) - x[1]
        g2 = x[1] + 1.1 * x[2] + 1.0
        g3 = x[0] - x[2] - 0.2
        return np.array([g1, g2, g3])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Three inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal integer rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 3.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class TwoReactorProblem(Engineer):
    """Two-Reactor Problem (RC11), seven variables, ``y1 = x5`` and ``y2 = x6`` binary.

    Chooses between two reactors to minimize production cost
    ``7.5*y1 + 5.5*y2 + 7*v1 + 6*v2 + 5*x_`` subject to four equalities
    (reactor selection, saturating conversions ``z1/z2`` summing to 10, feed
    balance, and selected-reactor output) and four capacity inequalities. This
    is the official CEC2020 formulation: D=7 with eight constraints total; the
    legacy enoppy version (D=8, nine constraints) encoded a different variant.
    With the Cal_par bounds the four equalities are jointly over-determined
    (the saturating conversion curves cannot reach ``z1 + z2 = 10`` while
    ``z1*y1 + z2*y2 = 10`` forces all output through one reactor), so no exactly
    feasible point exists in this box and the published optimum is unreachable;
    the formulas are still reproduced verbatim.
    """

    name = "Two-Reactor Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC11 with D=7, four equalities, four inequalities, Cal_par bounds."""
        super().__init__(
            n_dims=7,
            n_objs=1,
            n_cons=(RC_META[11][2]),
            n_eq_cons=4,
            n_ineq_cons=4,
            bounds=np.array([(0.0, 20.0), (0.0, 20.0), (0.0, 10.0), (0.0, 10.0), (-0.51, 1.49), (-0.51, 1.49), (0.0, 40.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[11]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the binary selections ``y1`` and ``y2`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose fifth and sixth components are integers.
        """
        x = np.array(x, dtype=float)
        x[4] = _matlab_round(x[4])
        x[5] = _matlab_round(x[5])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the binary variables internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x5`` and ``x6`` rounded half away from zero.
        """
        return self.amend_position(x)

    @staticmethod
    def _conversions(x: np.ndarray) -> tuple[float, float]:
        """Compute the intermediate reactor outputs ``z1`` and ``z2``.

        Parameters
        ----------
        x : np.ndarray
            Rounded candidate solution of length 7.

        Returns
        -------
        tuple[float, float]
            ``(z1, z2)`` from the saturating conversion curves.
        """
        z1 = 0.9 * (1.0 - np.exp(-0.5 * x[2])) * x[0]
        z2 = 0.8 * (1.0 - np.exp(-0.4 * x[3])) * x[1]
        return float(z1), float(z2)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the production cost after internal rounding of ``y1`` and ``y2``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        f1 = 7.5 * x[4] + 5.5 * x[5] + 7.0 * x[2] + 6.0 * x[3] + 5.0 * x[6]
        return np.array([f1])

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the raw four selection/balance/output equalities ``h(x)``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Four raw equality values (feasible when ``|h| <= epsilon``),
            computed on the internally rounded variables.
        """
        x = self.get_constraint_values(x)
        z1, z2 = self._conversions(x)
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[4] + x[5] - 1.0
        hx[1] = z1 + z2 - 10.0
        hx[2] = x[0] + x[1] - x[6]
        hx[3] = z1 * x[4] + z2 * x[5] - 10.0
        return hx

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the four capacity inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Four inequality values, computed on the internally rounded variables.
        """
        x = self.get_constraint_values(x)
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[2] - 10.0 * x[4]
        gx[1] = x[3] - 10.0 * x[5]
        gx[2] = x[0] - 20.0 * x[4]
        gx[3] = x[1] - 20.0 * x[5]
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints, equalities folded as ``|h| - epsilon <= 0``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Concatenation of four folded equalities and four inequalities.
        """
        return np.concatenate([equality_as_inequality(self.get_eq_cons(x), self.epsilon), self.get_ineq_cons(x)])

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal binary rounding.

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


class ProcessSynthesis02Problem(Engineer):
    """Process Synthesis Problem case 2 (RC12), seven variables, ``y1..y4`` binary.

    A small MINLP: quadratic deviation objective over three continuous process
    variables and four binary structure choices, with nine quadratic
    inequalities. The binaries are rounded internally.
    """

    name = "Process Synthesis Problem (case 2)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC12 with D=7, nine inequalities and bounds from Cal_par."""
        super().__init__(
            n_dims=7,
            n_objs=1,
            n_cons=(RC_META[12][2]),
            n_eq_cons=0,
            n_ineq_cons=9,
            bounds=np.array([(0.0, 100.0), (0.0, 100.0), (0.0, 100.0), (-0.51, 1.49), (-0.51, 1.49), (-0.51, 1.49), (-0.51, 1.49)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[12]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the four binary variables rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose last four components are integers.
        """
        x = np.array(x, dtype=float)
        x[3:] = _matlab_round(x[3:])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the binary variables internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x4..x7`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the synthesis objective after internal rounding.

        ``(y1-1)**2 + (y2-1)**2 + (y3-1)**2 - log(y4+1) + (x1-1)**22 + (x2-2)**2 + (x3-3)**2``

        The exponent 22 on the first term follows the official code
        (``(x1-1).^22``); most textbook statements of this classic problem use
        the square, which changes the landscape substantially.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        f1 = (x[3] - 1.0) ** 2 + (x[4] - 1.0) ** 2 + (x[5] - 1.0) ** 2 - np.log(x[6] + 1.0) + (x[0] - 1.0) ** 22 + (x[1] - 2.0) ** 2 + (x[2] - 3.0) ** 2
        return np.array([f1])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the nine inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 7.

        Returns
        -------
        np.ndarray
            Nine inequality values, computed on the internally rounded binaries.
        """
        x = self.get_constraint_values(x)
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[0] + x[1] + x[2] + x[3] + x[4] + x[5] - 5.0
        gx[1] = x[5] ** 2 + x[0] ** 2 + x[1] ** 2 + x[2] ** 2 - 5.5
        gx[2] = x[0] + x[3] - 1.2
        gx[3] = x[1] + x[4] - 1.8
        gx[4] = x[2] + x[5] - 2.5
        gx[5] = x[0] + x[6] - 1.2
        gx[6] = x[4] ** 2 + x[1] ** 2 - 1.64
        gx[7] = x[5] ** 2 + x[2] ** 2 - 4.25
        gx[8] = x[4] ** 2 + x[2] ** 2 - 4.64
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
            Nine inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal binary rounding.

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


class ProcessDesignProblem(Engineer):
    """Process Design Problem (RC13), five variables, ``y1 = x4`` and ``y2 = x5`` integer.

    Minimizes ``-5.357854*x1**2 - 0.835689*y1*x3 - 37.29329*y1 + 40792.141``
    subject to three polynomial inequalities built from the constant table
    ``a``. Both discrete variables are rounded internally. Unlike the classic
    textbook statement of this problem, the official code applies the ``x1``
    quadratic coefficient to ``x1**2`` (not ``x3**2``), so ``x1`` is pushed to
    its lower bound; the published optimum ``f* = 26887`` lies slightly below
    the Cal_par box at ``x1 = 17.85`` and is approached from inside it.
    """

    name = "Process Design Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC13 with D=5, three inequalities and bounds from Cal_par."""
        self.a = np.array([85.334407, 0.0056858, 0.0006262, 0.0022053, 80.51249, 0.0071317, 0.0029955, 0.0021813, 9.300961, 0.0047026, 0.0012547, 0.0019085])
        super().__init__(
            n_dims=5,
            n_objs=1,
            n_cons=(RC_META[13][2]),
            n_eq_cons=0,
            n_ineq_cons=3,
            bounds=np.array([(27.0, 45.0), (27.0, 45.0), (27.0, 45.0), (77.51, 102.49), (32.51, 45.49)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[13]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer variables ``y1`` and ``y2`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose fourth and fifth components are integers.
        """
        x = np.array(x, dtype=float)
        x[3] = _matlab_round(x[3])
        x[4] = _matlab_round(x[4])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the integer variables internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x4`` and ``x5`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the process design cost after internal rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        x1, x3, y1 = x[0], x[2], x[3]
        f1 = -5.357854 * x1**2 - 0.835689 * y1 * x3 - 37.29329 * y1 + 40792.141
        return np.array([f1])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the three design inequalities in the ``g(x) <= 0`` convention.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Three inequality values, computed on the internally rounded integers.
        """
        x = self.get_constraint_values(x)
        x1, x2, x3, y1, y2 = x
        a = self.a
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = a[0] + a[1] * y2 * x3 + a[2] * y1 * x2 - a[3] * y1 * y1 * x3 - 92.0
        gx[1] = a[4] + a[5] * y2 * x3 + a[6] * y1 * x2 + a[7] * x1**2 - 90.0 - 20.0
        gx[2] = a[8] + a[9] * y1 * x2 + a[10] * y1 * x1 + a[11] * x1 * x2 - 20.0 - 5.0
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Three inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal integer rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 5.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class MultiProductBatchPlantProblem(Engineer):
    """Multi-Product Batch Plant (RC14), ten variables, ``N1..N3`` integer.

    Minimizes tank capital cost ``alpha * sum(Nj * Vj**beta)`` subject to the
    horizon constraint, three per-tank capacity constraints combining both
    products (``S[0,j]*B1 + S[1,j]*B2 - Vj <= 0``), and six batch-time
    constraints; ten inequalities total, following the official evaluator.
    The published optimum ``f* = 53638.94`` lies on the boundary of a slightly
    larger box than Cal_par's (e.g. ``Nj = 1`` at ``V1 = 502``); inside the
    official bounds the constrained optimum sits on the ``V1`` lower bound at
    roughly ``6.6e4``, so this port reproduces the official code, not the paper's
    reported best-known value.
    """

    name = "Multi-Product Batch Plant"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC14 with D=10, ten inequalities and bounds from Cal_par."""
        self.S = np.array([[2.0, 3.0, 4.0], [4.0, 6.0, 3.0]])
        self.t = np.array([[8.0, 20.0, 8.0], [16.0, 4.0, 4.0]])
        self.H = 6000.0
        self.alp = 250.0
        self.beta = 0.6
        self.Q1 = 40000.0
        self.Q2 = 20000.0
        super().__init__(
            n_dims=10,
            n_objs=1,
            n_cons=(RC_META[14][2]),
            n_eq_cons=0,
            n_ineq_cons=10,
            bounds=np.array([(0.51, 3.49), (0.51, 3.49), (0.51, 3.49), (250.0, 2500.0), (250.0, 2500.0), (250.0, 2500.0), (6.0, 20.0), (4.0, 16.0), (40.0, 700.0), (10.0, 450.0)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[14]

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Return a copy of ``x`` with the integer tank counts ``N1..N3`` rounded.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.
        lb : np.ndarray, optional
            Lower bounds (unused).
        ub : np.ndarray, optional
            Upper bounds (unused).

        Returns
        -------
        np.ndarray
            Amended copy whose first three components are integers.
        """
        x = np.array(x, dtype=float)
        x[:3] = _matlab_round(x[:3])
        return x

    def get_constraint_values(self, x: np.ndarray) -> np.ndarray:
        """Round the integer variables internally, mirroring the MATLAB evaluator.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Copy of ``x`` with ``x1..x3`` rounded half away from zero.
        """
        return self.amend_position(x)

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the tank capital cost after internal rounding of ``N1..N3``.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        x = self.get_constraint_values(x)
        N1, N2, N3, V1, V2, V3 = x[:6]
        f1 = self.alp * (N1 * V1**self.beta + N2 * V2**self.beta + N3 * V3**self.beta)
        return np.array([f1])

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the ten inequalities in the ``g(x) <= 0`` convention.

        Mirrors the official ``prob_k == 14`` block: one production-horizon
        constraint, three per-tank capacities combining both products, and six
        minimum-batch-time constraints.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Ten inequality values, computed on the internally rounded counts.
        """
        x = self.get_constraint_values(x)
        N1, N2, N3, V1, V2, V3, TL1, TL2, B1, B2 = x
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = self.Q1 * TL1 / B1 + self.Q2 * TL2 / B2 - self.H
        gx[1] = self.S[0, 0] * B1 + self.S[1, 0] * B2 - V1
        gx[2] = self.S[0, 1] * B1 + self.S[1, 1] * B2 - V2
        gx[3] = self.S[0, 2] * B1 + self.S[1, 2] * B2 - V3
        gx[4] = self.t[0, 0] - N1 * TL1
        gx[5] = self.t[0, 1] - N2 * TL1
        gx[6] = self.t[0, 2] - N3 * TL1
        gx[7] = self.t[1, 0] - N1 * TL2
        gx[8] = self.t[1, 1] - N2 * TL2
        gx[9] = self.t[1, 2] - N3 * TL2
        return gx

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return all constraints (this problem has only inequalities).

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Ten inequality values.
        """
        return self.get_ineq_cons(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness, applying the internal integer rounding.

        Parameters
        ----------
        x : np.ndarray
            Candidate solution of length 10.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))
