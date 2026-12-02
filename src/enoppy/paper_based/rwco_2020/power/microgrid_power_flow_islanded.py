"""RC40 — Microgrid Power Flow (Islanded Case) (RWCO 2020).

The 38-bus islanded microgrid power flow with fixed droop set-points; the objective is
the squared power-mismatch residual (the power flow solved as a least-squares problem),
subject to the 76 current-injection equalities of all buses.

Ported from ``cec20_func.m`` (``prob_k == 40``) of Kumar et al. (2020), Swarm and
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
    _RC40_PC,
    _RC40_QC,
    _current_residuals_from_currents,
    _droop_state,
    _power_mismatch_squares,
    _PowerFlowProblem,
    _spread,
    _stack_equalities,
)


@define(
    mixins=(_PowerFlowProblem,),
    name="Microgrid Power Flow (Islanded Case)",
    bounds=np.vstack([np.array([(-1.0, 1.0)] * 74), np.array([(0.0, 2.0)] * 2)]),
    n_dims=76,
    n_cons=76,
    n_eq_cons=76,
    n_ineq_cons=0,
    f_global=F_GLOBAL[40],
)
class MicrogridPowerFlowIslandedProblem(EngineerProblem):
    """Microgrid power flow of the islanded case (RC40).

    The 38-bus microgrid admittance matrix is rebuilt from
    ``FunctionPS14_linedata.csv`` at every evaluation because the frequency droop
    ``w = x[74]`` scales the line reactances inside ``ybus``. The objective is the
    squared power-mismatch residual, i.e. solving the power flow as a
    least-squares problem; the 76 equalities are the current-injection mismatches
    of all buses.
    """

    def _state(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Unpack the islanded microgrid with its fixed droop set-points.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 76.

        Returns
        -------
        tuple
            ``(V, Psp, Qsp, curr)``.
        """
        xs = np.asarray(x, dtype=float)
        return _droop_state(xs, _spread(_RC40_PC, _DG_BUSES, _N38), _spread(_RC40_QC, _DG_BUSES, _N38))

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Return the squared active and reactive power mismatch of all buses.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 76.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        V, Psp, Qsp, curr = self._state(x)
        return np.array([_power_mismatch_squares(V, curr, Psp, Qsp, 0)])

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 76 raw current-injection equalities of all buses.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 76.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm]`` concatenated over buses 1-38.
        """
        V, Psp, Qsp, curr = self._state(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        return _stack_equalities(delIr, delIm)
