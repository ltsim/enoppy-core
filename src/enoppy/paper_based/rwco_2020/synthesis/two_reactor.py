"""RC11 — Two-Reactor Problem (RWCO 2020).

Chooses between two reactors to minimize production cost over seven variables,
with ``y1 = x5`` and ``y2 = x6`` binary, subject to four equalities (reactor
selection, saturating conversions ``z1/z2`` summing to 10, feed balance, and
selected-reactor output) and four capacity inequalities. Known quirk: the
equalities force ``z1 + z2 = 10`` through saturating conversion curves while
``g3/g4`` cap feed at 20 per active reactor; the formulae are reproduced
exactly as published.

Ported from ``cec20_func.m`` (``prob_k == 11``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, equality_as_inequality
from enoppy.paper_based.rwco_2020._matlab_helpers import matlab_round


@define(
    name="Two-Reactor Problem",
    bounds=np.array([(0.0, 20.0), (0.0, 20.0), (0.0, 10.0), (0.0, 10.0), (-0.51, 1.49), (-0.51, 1.49), (0.0, 40.0)]),
    n_dims=7,
    n_cons=RC_META[11][2],
    n_eq_cons=4,
    n_ineq_cons=4,
    f_global=F_GLOBAL[11],
)
class TwoReactorProblem(EngineerProblem):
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
        x[4] = matlab_round(x[4])
        x[5] = matlab_round(x[5])
        return x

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

    def objectives(self, x: np.ndarray) -> np.ndarray:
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
        x = self.amend_position(x)
        f1 = 7.5 * x[4] + 5.5 * x[5] + 7.0 * x[2] + 6.0 * x[3] + 5.0 * x[6]
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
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
        x = self.amend_position(x)
        z1, z2 = self._conversions(x)
        hx = np.zeros(self.n_eq_cons)
        hx[0] = x[4] + x[5] - 1.0
        hx[1] = z1 + z2 - 10.0
        hx[2] = x[0] + x[1] - x[6]
        hx[3] = z1 * x[4] + z2 * x[5] - 10.0
        return hx

    def inequalities(self, x: np.ndarray) -> np.ndarray:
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
        x = self.amend_position(x)
        gx = np.zeros(self.n_ineq_cons)
        gx[0] = x[2] - 10.0 * x[4]
        gx[1] = x[3] - 10.0 * x[5]
        gx[2] = x[0] - 20.0 * x[4]
        gx[3] = x[1] - 20.0 * x[5]
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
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
        return np.concatenate([equality_as_inequality(self.equalities(x), self.epsilon), self.inequalities(x)])
