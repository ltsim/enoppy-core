"""RC35 — Optimal Sizing of Distributed Generation for Active Power Loss Minimization (RWCO 2020).

A 38-bus radial distribution network with five DG units and voltage-dependent ZIP loads;
the objective is the total active power loss, subject to 148 power-flow equalities of
buses 2-38.

Quirk of the official code, reproduced faithfully: RC35 ignores its ``FunctionPS2_Q.csv``
load magnitudes, i.e. the reactive-power mismatch never subtracts a DG reactive output
even though the table is loaded.

Ported from ``cec20_func.m`` (``prob_k == 35``) of Kumar et al. (2020), Swarm and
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
    name="Optimal Sizing of Distributed Generation for Active Power Loss Minimization",
    bounds=np.array([(-1.0, 1.0)] * 153),
    n_dims=153,
    n_cons=148,
    n_eq_cons=148,
    n_ineq_cons=0,
    f_global=F_GLOBAL[35],
)
class OptimalSizingDGActivePowerLossProblem(EngineerProblem):
    """Optimal sizing of distributed generation for active power loss (RC35).

    A 38-bus radial distribution network with five DG units at buses 34-38 and
    voltage-dependent ZIP loads. The objective is total active power loss, i.e.
    the slack-bus injection plus the specified bus powers; the 148 equalities are
    the current-injection and power-mismatch equations of buses 2-38.

    Note that the official MATLAB block comments out ``Qdg`` and builds the
    reactive-power mismatch as ``Qsp + load``, without subtracting any DG
    reactive output, even though ``FunctionPS2_Q.csv`` is loaded. That is
    reproduced here verbatim.
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the active power loss ``real(V1*conj(I1)) + sum(Psp)``.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 153.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        V, curr, Psp, _ = _dg_schedules(x)
        f1 = float(np.real(V[0] * np.conj(curr[0]))) + float(np.sum(Psp[1:_N38]))
        return np.array([f1])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 148 raw power-flow equalities of buses 2-38.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 153 or 158.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm, delP, delQ]`` for buses 2-38, in that order.
        """
        V, curr, Psp, Qsp = _dg_schedules(x)
        xs = np.asarray(x, dtype=float)
        Pdg = _spread(xs[148:153], _DG_BUSES, _N38)
        Qdg = _spread(xs[153:158], _DG_BUSES, _N38) if len(xs) > 153 else np.zeros(_N38)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        delP = Psp - Pdg + _voltage_load(V, _load_table("P"))
        # MATLAB's RC35 never subtracts a reactive DG output; Qdg is all zeros there.
        delQ = Qsp - Qdg + _voltage_load(V, _load_table("Q"))
        return _stack_equalities(delIr[1:], delIm[1:], delP[1:], delQ[1:])
