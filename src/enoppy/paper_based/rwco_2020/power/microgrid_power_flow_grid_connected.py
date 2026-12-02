"""RC41 — Microgrid Power Flow (Grid-Connected Case) (RWCO 2020).

The 38-bus microgrid fed by the utility at bus 1 with fixed DG and capacitor outputs;
only the 37 complex bus voltages are decisions, and the squared power-mismatch objective
is restricted to buses 2-38 against the 74 current-injection equalities of those buses.

Ported from ``cec20_func.m`` (``prob_k == 41``) of Kumar et al. (2020), Swarm and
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
    _RC41_PDG,
    _RC41_QDG,
    _admittance,
    _bus_vector,
    _current_residuals_from_currents,
    _load_table,
    _power_mismatch_squares,
    _PowerFlowProblem,
    _spread,
    _stack_equalities,
    _voltage_load,
)


@define(
    mixins=(_PowerFlowProblem,),
    name="Microgrid Power Flow (Grid-Connected Case)",
    bounds=np.array([(-1.0, 1.0)] * 74),
    n_dims=74,
    n_cons=74,
    n_eq_cons=74,
    n_ineq_cons=0,
    f_global=F_GLOBAL[41],
)
class MicrogridPowerFlowGridConnectedProblem(EngineerProblem):
    """Microgrid power flow of the grid-connected case (RC41).

    The same 38-bus microgrid, now fed by the utility at bus 1 with fixed DG and
    capacitor outputs (0.2 and 0.18 per unit at buses 34-38). Only the 37 complex
    bus voltages are decisions; the objective is again the squared power
    mismatch, restricted to buses 2-38, against the 74 current-injection
    equalities of those buses.
    """

    def _injections(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Return ``(V, Psp, Qsp, curr)`` for the grid-connected microgrid.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 74.

        Returns
        -------
        tuple
            Voltages, specified active/reactive bus powers and current injections.
        """
        x = np.asarray(x, dtype=float)
        V = _bus_vector(x[0:37], x[37:74], _N38)
        V[0] = 1.0
        Pdg = _spread(np.full(len(_DG_BUSES), _RC41_PDG), _DG_BUSES, _N38)
        Qdg = _spread(np.full(len(_DG_BUSES), _RC41_QDG), _DG_BUSES, _N38)
        Psp = Pdg - _voltage_load(V, _load_table("P"))
        Qsp = Qdg - _voltage_load(V, _load_table("Q"))
        return V, Psp, Qsp, _admittance("FunctionPS2") @ V

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the squared active and reactive power mismatch of buses 2-38.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 74.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        V, Psp, Qsp, curr = self._injections(x)
        return np.array([_power_mismatch_squares(V, curr, Psp, Qsp, 1)])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 74 raw current-injection equalities of buses 2-38.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 74.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm]`` for buses 2-38.
        """
        V, Psp, Qsp, curr = self._injections(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        return _stack_equalities(delIr[1:], delIm[1:])
