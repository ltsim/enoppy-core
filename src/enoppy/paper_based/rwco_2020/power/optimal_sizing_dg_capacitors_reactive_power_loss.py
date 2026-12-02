"""RC36 — Optimal Sizing of Distributed Generation (DG) and Capacitors for Reactive Power Loss Minimization (RWCO 2020).

The same 38-bus network and decision layout as RC35 with ten extra variables for the
reactive output of the five DG units; the objective averages the active and the reactive
power loss, subject to 148 power-flow equalities of buses 2-38.

Ported from ``cec20_func.m`` (``prob_k == 36``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._power_flow import (
    _DG_BUSES,
    _N38,
    _current_residuals_from_currents,
    _dg_schedules,
    _load_table,
    _PowerFlowProblem,
    _spread,
    _stack_equalities,
    _voltage_load,
)


@define(
    mixins=(_PowerFlowProblem,),
    name="Optimal Sizing of Distributed Generation (DG) and Capacitors for Reactive Power Loss Minimization",
    bounds=np.array([(-1.0, 1.0)] * 158),
    n_dims=158,
    n_cons=148,
    n_eq_cons=148,
    n_ineq_cons=0,
    f_global=F_GLOBAL[36],
)
class OptimalSizingDGCapacitorsReactivePowerLossProblem(EngineerProblem):
    """Optimal sizing of DGs and capacitors for reactive power loss (RC36).

    Same 38-bus network and decision layout as RC35 with ten extra variables for
    the reactive output of the five DG units (i.e. the capacitor banks). The
    objective averages the active and the reactive power loss.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return half the active plus half the reactive power loss.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 158.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        V, curr, Psp, Qsp = _dg_schedules(x)
        S1 = V[0] * np.conj(curr[0])
        f1 = 0.5 * (float(np.real(S1)) + float(np.sum(Psp[1:_N38]))) + 0.5 * (float(np.imag(S1)) + float(np.sum(Qsp[1:_N38])))
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 148 raw power-flow equalities of buses 2-38.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 158.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm, delP, delQ]`` for buses 2-38, in that order.
        """
        V, curr, Psp, Qsp = _dg_schedules(x)
        xs = np.asarray(x, dtype=float)
        Pdg = _spread(xs[148:153], _DG_BUSES, _N38)
        Qdg = _spread(xs[153:158], _DG_BUSES, _N38)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        delP = Psp - Pdg + _voltage_load(V, _load_table("P"))
        delQ = Qsp - Qdg + _voltage_load(V, _load_table("Q"))
        return _stack_equalities(delIr[1:], delIm[1:], delP[1:], delQ[1:])
