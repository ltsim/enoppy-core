"""RC37 — Optimal Power Flow (Minimization of Active Power Loss) (RWCO 2020).

The IEEE 30-bus optimal power flow whose objective is the active power loss, subject to
the 116 power-flow equalities of buses 2-30.

Ported from ``cec20_func.m`` (``prob_k == 37``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import _active_power_loss, _IEEEThirtyBusProblem


@define(mixins=(_IEEEThirtyBusProblem,), name="Optimal Power Flow (Minimization of Active Power Loss)", f_global=F_GLOBAL[37])
class OptimalPowerFlowActivePowerLossProblem(EngineerProblem):
    """Optimal power flow minimizing active power loss (RC37)."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the active power loss ``real(V1*conj(I1)) + sum(Psp)``.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = _active_power_loss(x)
        return np.array([f1])
