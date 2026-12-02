"""RC34 — Optimal Sizing of Single Phase DG with Reactive Power Support for Phase Balancing at Main Transformer/Grid (RWCO 2020).

On a 30-bus unbalanced four-wire network the objective is the magnitude imbalance of the
neutral and a-phase currents at the main transformer, subject to 108 power-flow equalities
of buses 4-30.

Ported from ``cec20_func.m`` (``prob_k == 34``) of Kumar et al. (2020), Swarm and
Evolutionary Computation 56:100693.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, load_data

from ._power_flow import (
    _DG_BUSES_30,
    _N30,
    _PHASE_B,
    _PHASE_C,
    _admittance,
    _bus_vector,
    _current_residuals_from_currents,
    _PowerFlowProblem,
    _spread,
    _stack_equalities,
)


@define(
    mixins=(_PowerFlowProblem,),
    name="Optimal Sizing of Single Phase DG with Reactive Power Support for Phase Balancing at Main Transformer/Grid",
    bounds=np.array([(-1.0, 1.0)] * 118),
    n_dims=118,
    n_cons=108,
    n_eq_cons=108,
    n_ineq_cons=0,
    f_global=F_GLOBAL[34],
)
class OptimalSizingSinglePhaseDGPhaseBalancingProblem(EngineerProblem):
    """Optimal sizing of single-phase DGs for phase balancing (RC34).

    On a 30-bus unbalanced four-wire network the decision vector holds the 27
    complex load-bus voltages, the specified active and reactive powers of those
    buses, and the active and reactive outputs of the five single-phase DGs at
    buses 9, 16, 21, 24 and 30. The objective is the magnitude imbalance of the
    neutral and ``a``-phase currents at the main transformer, and the 108
    equalities are the real/imaginary current injections and the active/reactive
    power mismatches of buses 4-30.
    """

    @staticmethod
    def _voltages(x: np.ndarray) -> np.ndarray:
        """Return the 30 bus voltages: three fixed phases plus 27 decision voltages.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 118.

        Returns
        -------
        np.ndarray
            Complex voltage vector of length 30.
        """
        V = _bus_vector(np.asarray(x, dtype=float)[0:27], x[27:54], _N30, leading_buses=3)
        V[0] = 1.0
        V[1] = _PHASE_B
        V[2] = _PHASE_C
        return V

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the transformer current imbalance to minimize.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 118.

        Returns
        -------
        np.ndarray
            Single-element objective vector ``|I_a + I_b + I_c| + |I_a + a*I_b + a**2*I_c|``.
        """
        curr = _admittance("FunctionPS1") @ self._voltages(x)
        f1 = abs(curr[0] + curr[1] + curr[2]) + abs(curr[0] + _PHASE_B * curr[1] + _PHASE_C * curr[2])
        return np.array([float(f1)])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 108 raw power-flow equalities of buses 4-30.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 118.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm, delP, delQ]`` for buses 4-30, in that order.
        """
        V = self._voltages(x)
        x = np.asarray(x, dtype=float)
        Psp = _spread(x[54:81], np.arange(3, _N30), _N30)
        Qsp = _spread(x[81:108], np.arange(3, _N30), _N30)
        Pdg = _spread(x[108:113], _DG_BUSES_30, _N30)
        Qdg = _spread(x[113:118], _DG_BUSES_30, _N30)
        delIr, delIm = _current_residuals_from_currents(_admittance("FunctionPS1") @ V, Psp, Qsp, V)
        delP = Psp - Pdg - load_data("FunctionPS1_P.csv")
        delQ = Qsp - Qdg - load_data("FunctionPS1_Q.csv")
        return _stack_equalities(delIr[3:], delIm[3:], delP[3:], delQ[3:])
