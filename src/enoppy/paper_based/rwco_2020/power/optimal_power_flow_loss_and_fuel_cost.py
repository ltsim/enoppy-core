"""RC39 — Optimal Power Flow (Active Power Loss and Fuel Cost) (RWCO 2020).

The IEEE 30-bus optimal power flow whose objective adds ``0.75*sum(Pg - P)`` to the fuel
cost of RC38, subject to the 116 power-flow equalities of buses 2-30.

Quirk of the official code, reproduced faithfully: the slack-bus generation is added to
the generator vector after the current injections have been computed, so the extra term
mixes dispatch, load and slack generation.

Ported from ``cec20_func.m`` (``prob_k == 39``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import _IEEEThirtyBusProblem, _loss_and_fuel


@define(mixins=(_IEEEThirtyBusProblem,), name="Optimal Power Flow (Active Power Loss and Fuel Cost)", f_global=F_GLOBAL[39])
class OptimalPowerFlowLossAndFuelCostProblem(EngineerProblem):
    """Optimal power flow minimizing active power loss and fuel cost (RC39).

    MATLAB adds ``0.75*sum(Pg - P)`` to the fuel cost of RC38. There ``Pg`` is
    the full 30-bus generator vector *after* the slack-bus injection has been
    written into ``Pg(1)``, and ``P`` is the constant load table, so the extra
    term mixes dispatch, load and slack generation exactly as the official code
    does.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the fuel cost plus ``0.75*sum(Pg - P)``.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        f1 = _loss_and_fuel(x)
        return np.array([f1])
