"""RC38 — Optimal Power Flow (Minimization of Fuel Cost) (RWCO 2020).

The IEEE 30-bus optimal power flow whose objective is the quadratic fuel cost of the six
generator buses, subject to the 116 power-flow equalities of buses 2-30.

Quirk of the official code, reproduced faithfully: the slack-bus generation is added to
the generator vector after the current injections have been computed.

Ported from ``cec20_func.m`` (``prob_k == 38``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import _fuel_cost, _IEEEThirtyBusProblem


@define(mixins=(_IEEEThirtyBusProblem,), name="Optimal Power Flow (Minimization of Fuel Cost)", f_global=F_GLOBAL[38])
class OptimalPowerFlowFuelCostProblem(EngineerProblem):
    """Optimal power flow minimizing fuel cost (RC38)."""

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the quadratic fuel cost of the six generators.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([_fuel_cost(x)])
