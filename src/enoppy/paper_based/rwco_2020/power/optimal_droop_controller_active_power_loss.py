"""RC42 — Optimal Setting of Droop Controller for Minimization of Active Power Loss in Islanded Microgrids (RWCO 2020).

The islanded microgrid whose droop-controller set-points (five DG active powers and five
capacitor reactive powers, bounded ``[0, 500]``) are decisions; the objective is the total
specified active power over all buses.

Quirk of the official code, reproduced faithfully: the droop variable multiplies the line
reactances inside the admittance matrix, and the controller gains it bounds at 500.

Ported from ``cec20_func.m`` (``prob_k == 42``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import _droop_controller_state, _DroopControllerProblem


@define(mixins=(_DroopControllerProblem,), name="Optimal Setting of Droop Controller for Minimization of Active Power Loss in Islanded Microgrids", f_global=F_GLOBAL[42])
class OptimalDroopControllerActivePowerLossProblem(EngineerProblem):
    """Optimal droop controller settings minimizing active power loss (RC42)."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the total specified active power ``sum(Psp)`` over all buses.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 86.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        _, Psp, _, _ = _droop_controller_state(x)
        return np.array([float(np.sum(Psp))])
