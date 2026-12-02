"""RC18 — Pressure Vessel Design (RWCO 2020).

Minimizes the fabrication cost of a cylindrical pressure vessel over the two
shell thicknesses, the inner radius and the half-length, subject to four
stress- and volume-related inequalities.

Ported from ``cec20_func.m`` (``prob_k == 18``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[18][0], bounds=np.array([(0.51, 99.49), (0.51, 99.49), (10.0, 200), (10.0, 200)]), n_dims=4, n_cons=4, n_ineq_cons=4, f_global=F_GLOBAL[18])
class PressureVesselDesignProblem(EngineerProblem):
    """Pressure vessel design. [x1, x2, x3, x4].

    ``x1`` and ``x2`` are rounded to multiples of 0.0625 inside the evaluator,
    exactly like the MATLAB black box.
    """

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Snap the two thickness variables to the 0.0625 grid MATLAB rounds to."""
        x = as_float(x)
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
