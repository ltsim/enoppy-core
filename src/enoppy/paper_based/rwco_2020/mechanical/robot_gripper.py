"""RC24 — Robot Gripper Problem (RWCO 2020).

Minimizes the sum of two negative gripping forces of a robot gripper over
seven linkage parameters, subject to seven kinematic inequalities.

Ported from ``cec20_func.m`` (``prob_k == 24``) of Kumar et al. (2020),
Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float, sanitize_nonfinite
from enoppy.paper_based.rwco_2020._matlab_helpers import obj11


@define(
    name=RC_META[24][0], bounds=np.array([(10, 150), (10, 150), (100, 200), (0, 50), (10, 150), (100, 300), (1, 3.14)]), n_dims=7, n_cons=7, n_ineq_cons=7, f_global=F_GLOBAL[24]
)
class RobotGripperProblem(EngineerProblem):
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

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        x = as_float(x)
        with np.errstate(all="ignore"):
            try:
                f1 = -obj11(x, 2) - obj11(x, 1)
            except Exception:
                f1 = np.nan
        return sanitize_nonfinite(f1)

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        x = as_float(x)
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
            return sanitize_nonfinite(gx)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
