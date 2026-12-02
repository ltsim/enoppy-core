"""RC43 — Optimal Setting of Droop Controller for Minimization of Reactive Power Loss in Islanded Microgrids (RWCO 2020).

The islanded microgrid whose droop-controller set-points (five DG active powers and five
capacitor reactive powers, bounded ``[0, 500]``) are decisions; the objective is half the
sum of the specified reactive and active power.

Quirk of the official code, reproduced faithfully: the droop variable multiplies the line
reactances inside the admittance matrix, and the controller gains it bounds at 500.

Ported from ``cec20_func.m`` (``prob_k == 43``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import _droop_controller_state, _DroopControllerProblem


@define(mixins=(_DroopControllerProblem,), name="Optimal Setting of Droop Controller for Minimization of Reactive Power Loss in Islanded Microgrids", f_global=F_GLOBAL[43])
class OptimalDroopControllerReactivePowerLossProblem(EngineerProblem):
    """Optimal droop controller settings minimizing reactive power loss (RC43)."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return half the sum of specified reactive and active power.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 86.

        Returns
        -------
        np.ndarray
            Single-element objective vector ``0.5*(sum(Qsp) + sum(Psp))``.
        """
        _, Psp, Qsp, _ = _droop_controller_state(x)
        return np.array([0.5 * (float(np.sum(Qsp)) + float(np.sum(Psp)))])
