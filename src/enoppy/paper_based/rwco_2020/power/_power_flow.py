"""Shared power-flow machinery for RC34-RC43 of the RWCO 2020 suite.

Admittance tables, bus-vector assembly, the current-residual and
power-mismatch helpers, and the three private base classes
(``_PowerFlowProblem``, ``_IEEEThirtyBusProblem``, ``_DroopControllerProblem``)
ported from the official MATLAB evaluator (Kumar et al. 2020, Swarm and
Evolutionary Computation 56:100693, DOI 10.1016/j.swevo.2020.100693; source
https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation).

Private module -- import from it only inside the ``rwco_2020`` package.
"""

from __future__ import annotations

import functools
from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import equality_as_inequality, load_data
from enoppy.paper_based.rwco_2020._matlab_helpers import ybus

# --- Shared data tables (MATLAB ``persistent G B P Q L``) -------------------


@functools.cache
def _admittance(prefix: str) -> np.ndarray:
    """Return the bus admittance matrix ``Y = G + 1j*B`` of one network table.

    Parameters
    ----------
    prefix : str
        Table stem, either ``"FunctionPS1"``, ``"FunctionPS2"`` or
        ``"FunctionPS11"``.

    Returns
    -------
    np.ndarray
        Complex ``n_buses x n_buses`` admittance matrix.
    """
    return load_data(f"{prefix}_G.csv") + 1j * load_data(f"{prefix}_B.csv")


#: Distribution buses hosting the five DG units / capacitors of the 38-bus network.
_DG_BUSES: Final[np.ndarray] = Static[np.array([34, 35, 36, 37, 38], dtype=int) - 1]

#: Generator buses of the IEEE 30-bus network (RC37-RC39), MATLAB numbering.
_GEN_BUSES: Final[np.ndarray] = Static[np.array([2, 13, 22, 23, 27], dtype=int) - 1]

#: All six generator buses used by the fuel-cost objective (RC38-RC39), MATLAB numbering.
_FUEL_BUSES: Final[np.ndarray] = Static[np.array([1, 2, 13, 22, 23, 27], dtype=int) - 1]

#: Fuel-cost coefficients ``a1, b1, c1`` of MATLAB ``prob_k == 38``.
_FUEL_A: Final[np.ndarray] = Static[np.zeros(6)]
_FUEL_B: Final[np.ndarray] = Static[[2.0, 1.75, 1.0, 3.25, 3.0, 3.0]]
_FUEL_C: Final[np.ndarray] = Static[[0.02, 0.0175, 0.0625, 0.00834, 0.025, 0.0025]]

#: Fixed DG dispatch of the grid-connected microgrid (RC41).
_RC41_PDG = 0.2
_RC41_QDG = 0.18

#: Droop denominators of the islanded microgrid (RC40): ``Pc = 1/m_dc``, ``Qc = 1/R_dc``.
_RC40_PC: Final[np.ndarray] = Static[1.0 / np.array([0.005102, 0.001502, 0.004506, 0.002253, 0.002253])]
_RC40_QC: Final[np.ndarray] = Static[1.0 / np.array([0.05, 0.03, 0.05, 0.01, 0.1])]

#: Complex rotations of the three transformer phases of the unbalanced network (RC34).
_PHASE_B: Final[np.ndarray] = Static[np.exp(1j * 4 * np.pi / 3)]
_PHASE_C: Final[np.ndarray] = Static[np.exp(1j * 2 * np.pi / 3)]

#: Number of buses of each network (the slack bus is bus 1, excluded from ``h`` where MATLAB does so).
_N30 = 30
_N38 = 38


#: DG buses of the 30-bus unbalanced network (RC34).
_DG_BUSES_30: Final[np.ndarray] = Static[np.array([9, 16, 21, 24, 30], dtype=int) - 1]


def _ieee_bounds() -> np.ndarray:
    """Build the IEEE 30-bus box, then freeze it.

    The official code starts from ``[-1, 1]`` for every normalized variable and
    patches the ten generator dispatches with ``xmin37(117:126) = 0``. Doing that
    in a module constant would leave a mutable table shared by three problems, so
    the patch happens here and :class:`~enoppy.functions.Static` hands the result over.

    Returns
    -------
    np.ndarray
        The read-only ``(126, 2)`` bound matrix of RC37-RC39.
    """
    bounds = np.array([(-1.0, 1.0)] * 126)
    bounds[116:126, 0] = 0.0
    return Static[bounds]


#: Bounds of the IEEE 30-bus optimal power flows RC37-RC39: normalized variables except the
#: ten generator dispatches, which MATLAB puts in ``[0, 1]`` via ``xmin37(117:126) = 0``.
_IEEE_BOUNDS = _ieee_bounds()

#: Bounds of the droop-controller problems RC42/RC43: normalized voltages, droop/slack in
#: ``[0, 2]`` (MATLAB ``xmin42(75:76)``/``xmax42(75:76)``) and gains in ``[0, 500]``.
_DROOP_BOUNDS: Final[np.ndarray] = Static[np.vstack([np.array([(-1.0, 1.0)] * 74), np.array([(0.0, 2.0)] * 2), np.array([(0.0, 500.0)] * 10)])]


def _spread(values: np.ndarray, buses: np.ndarray, size: int) -> np.ndarray:
    """Scatter ``values`` into the entries selected by ``buses`` of a zero vector.

    Parameters
    ----------
    values : np.ndarray
        Per-unit-generator quantities.
    buses : np.ndarray
        Zero-based bus indices receiving them.
    size : int
        Length of the returned bus vector.

    Returns
    -------
    np.ndarray
        Bus-aligned vector of length ``size``.
    """
    out = np.zeros(size, dtype=float)
    out[buses] = np.asarray(values, dtype=float)
    return out


def _bus_vector(real_parts: np.ndarray, imag_parts: np.ndarray, size: int, leading_buses: int = 1) -> np.ndarray:
    """Assemble a bus-aligned complex vector from its real and imaginary halves.

    Mirrors MATLAB's ``V(a:n) = x(i:j) + 1j*x(k:l)``: the supplied halves fill
    buses ``leading_buses + 1`` onwards and any shorter vector leaves the
    remaining buses at zero, exactly as MATLAB's preallocated column does. Bus 1
    therefore stays zero until the caller fixes it, either with MATLAB's
    ``V(1) = 1`` or with the balanced three-phase values of RC34.

    Parameters
    ----------
    real_parts : np.ndarray
        Real parts of the buses being filled.
    imag_parts : np.ndarray
        Imaginary parts of the buses being filled.
    size : int
        Number of buses.
    leading_buses : int
        Number of buses before the filled ones (1 for a slack bus, 3 for the
        transformer phases of the unbalanced network of RC34).

    Returns
    -------
    np.ndarray
        Complex vector of length ``size``.
    """
    V = np.zeros(size, dtype=np.complex128)
    n = min(size - leading_buses, len(np.asarray(real_parts, dtype=float)))
    V[leading_buses : leading_buses + n] = np.asarray(real_parts, dtype=float)[:n] + 1j * np.asarray(imag_parts, dtype=float)[:n]
    return V


@functools.cache
def _load_table(kind: str) -> np.ndarray:
    """Return the active (``"P"``) or reactive (``"Q"``) load table of the 38-bus network.

    Parameters
    ----------
    kind : str
        Either ``"P"`` or ``"Q"``.

    Returns
    -------
    np.ndarray
        The ``38 x 6`` table ``FunctionPS2_P.csv`` or ``FunctionPS2_Q.csv``.
    """
    return load_data(f"FunctionPS2_{kind}.csv")


def _voltage_load(V: np.ndarray, table: np.ndarray) -> np.ndarray:
    """Evaluate MATLAB's voltage-dependent load ``T(:,1).*(abs(V)./T(:,5)).^T(:,6)``.

    Parameters
    ----------
    V : np.ndarray
        Complex bus voltages.
    table : np.ndarray
        Load table whose column 1 holds the rated power, column 5 the rated
        voltage and column 6 the exponent (ZIP-style polynomial model).

    Returns
    -------
    np.ndarray
        Real active or reactive load at each bus.
    """
    return np.asarray(table[:, 0] * (np.abs(V) / table[:, 4]) ** table[:, 5], dtype=float)


def _droop_state(x: np.ndarray, pc: np.ndarray, qc: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Unpack an islanded-microgrid decision vector whose DG set-points are ``pc`` and ``qc``.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 76 or 86; its first 74 entries hold the bus
        voltages and entries 75-76 the frequency droop and the slack voltage.
    pc : np.ndarray
        Active power injected at the five DG buses (zeros elsewhere).
    qc : np.ndarray
        Reactive power injected at the five capacitor buses (zeros elsewhere).

    Returns
    -------
    tuple
        ``(V, Psp, Qsp, curr)``, the bus currents ``ybus(linedata, w) @ V`` last.
    """
    x = np.asarray(x, dtype=float)
    w = float(x[74])
    V = _bus_vector(x[0:37], x[37:74], _N38)
    V[0] = float(x[75]) + 1e-5
    Vr, Vm = np.real(V), np.imag(V)
    Psp = pc * (1.0 - w) - _voltage_load(V, _load_table("P"))
    Qsp = qc * (1.0 - np.sqrt(Vr**2 + Vm**2)) - _voltage_load(V, _load_table("Q"))
    return V, Psp, Qsp, _microgrid_admittance(w) @ V


def _dg_schedules(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Unpack the 38-bus DG problems RC35 and RC36 into voltages, currents and schedules.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 153 or 158.

    Returns
    -------
    tuple
        ``(V, curr, Psp, Qsp)``, with ``curr`` the bus currents ``Y @ V``.
    """
    x = np.asarray(x, dtype=float)
    V = _bus_vector(x[0:37], x[37:74], _N38)
    V[0] = 1.0
    Psp = _spread(x[74:111], np.arange(1, _N38), _N38)
    Qsp = _spread(x[111:148], np.arange(1, _N38), _N38)
    return V, _admittance("FunctionPS2") @ V, Psp, Qsp


def _stack_equalities(*parts: np.ndarray) -> np.ndarray:
    """Concatenate the equality blocks in the order MATLAB stacks them."""
    return np.concatenate([np.asarray(p, dtype=float).ravel() for p in parts])


def _power_mismatch_squares(V: np.ndarray, curr: np.ndarray, Psp: np.ndarray, Qsp: np.ndarray, start: int) -> float:
    """Return the squared power mismatch that makes the objective of RC40 and RC41.

    Both microgrid problems treat the power flow as a least-squares problem,
    ``sum(delP**2) + sum(delQ**2)``, comparing the specified bus powers with the
    rectangular-form injections ``Vr*Ir + Vm*Im`` and ``Vm*Ir - Vr*Im``.

    Parameters
    ----------
    V : np.ndarray
        Complex bus voltages.
    curr : np.ndarray
        Bus currents ``Y @ V``.
    Psp : np.ndarray
        Specified active bus powers.
    Qsp : np.ndarray
        Specified reactive bus powers.
    start : int
        Zero-based index of the first bus included in the sum; 1 excludes the
        slack bus as MATLAB does for RC41, 0 keeps every bus as RC40 does.

    Returns
    -------
    float
        The summed squared mismatch.
    """
    Vr, Vm = np.real(V)[start:], np.imag(V)[start:]
    Ir, Im = np.real(curr)[start:], np.imag(curr)[start:]
    delP = np.asarray(Psp)[start:] - (Vr * Ir + Vm * Im)
    delQ = np.asarray(Qsp)[start:] - (Vm * Ir - Vr * Im)
    return float(np.sum(delP**2) + np.sum(delQ**2))


def _microgrid_admittance(w: float) -> np.ndarray:
    """Build the islanded-microgrid admittance matrix ``ybus(linedata, w)``.

    Parameters
    ----------
    w : float
        Frequency droop scaling every line reactance, MATLAB's ``f`` argument.

    Returns
    -------
    np.ndarray
        Complex ``38 x 38`` admittance matrix.
    """
    return ybus(load_data("FunctionPS14_linedata.csv"), float(w))


def _current_residuals_from_currents(curr: np.ndarray, Psp: np.ndarray, Qsp: np.ndarray, V: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Split ``Y*V - conj((Psp + 1j*Qsp)./V)`` into real and imaginary parts.

    Parameters
    ----------
    curr : np.ndarray
        Bus currents ``Y*V``.
    Psp : np.ndarray
        Specified active bus powers.
    Qsp : np.ndarray
        Specified reactive bus powers.
    V : np.ndarray
        Complex bus voltages.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        ``(delIr, delIm)``.
    """
    spI = np.conj((Psp + 1j * Qsp) / V)
    return np.real(curr) - np.real(spI), np.imag(curr) - np.imag(spI)


@define(name="Power system optimization problem")
class _PowerFlowProblem(EngineerProblem):
    """Shared plumbing of the constrained power-system problems (RC34-RC44).

    Subclasses supply their raw equality residuals in :meth:`equalities` and,
    when they have any, their raw inequality residuals in :meth:`inequalities`.
    The competition folding ``|h| - epsilon`` and the penalized evaluation are
    inherited unchanged. Problems without equalities, i.e. RC44, simply do not
    override :meth:`equalities`.
    """

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Return the inequality residuals (feasible means ``g(x) <= 0``).

        Parameters
        ----------
        x : np.ndarray
            Decision vector within the problem bounds.

        Returns
        -------
        np.ndarray
            Empty vector unless a subclass overrides this hook.
        """
        return np.zeros(0, dtype=float)

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Return every constraint as ``g(x) <= 0``, equalities folded via ``|h| - epsilon``.

        Parameters
        ----------
        x : np.ndarray
            Decision vector within the problem bounds.

        Returns
        -------
        np.ndarray
            The inequalities followed by ``|h(x)| - epsilon`` for each equality.
        """
        gx = np.atleast_1d(np.asarray(self.inequalities(x), dtype=float)).ravel()
        hx = equality_as_inequality(self.equalities(x), self.epsilon)
        if hx.size:
            gx = np.concatenate([gx, hx])
        return gx


def _dispatch(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Unpack the IEEE 30-bus schedules and their power-flow currents.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 126.

    Returns
    -------
    tuple
        ``(V, curr, Psp, Qsp, Pg, Qg)``, with ``curr`` the bus currents ``Y @ V``.
    """
    x = np.asarray(x, dtype=float)
    V = _bus_vector(x[0:29], x[29:58], _N30)
    V[0] = 1.0
    Psp = _spread(x[58:87], np.arange(1, _N30), _N30)
    Qsp = _spread(x[87:116], np.arange(1, _N30), _N30)
    Pg = _spread(x[116:121], _GEN_BUSES, _N30)
    Qg = _spread(x[121:126], _GEN_BUSES, _N30)
    return V, _admittance("FunctionPS11") @ V, Psp, Qsp, Pg, Qg


def _active_power_loss(x: np.ndarray) -> float:
    """Return MATLAB's loss objective ``real(V1*conj(I1)) + sum(Psp(2:30))``.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 126.

    Returns
    -------
    float
        Active power loss in per unit.
    """
    V, curr, Psp = _dispatch(x)[:3]
    return float(np.real(V[0] * np.conj(curr[0]))) + float(np.sum(Psp[1:_N30]))


def _fuel_cost(x: np.ndarray) -> float:
    """Return the quadratic fuel cost summed over the six generator buses.

    Following MATLAB, the slack-bus injection is written into ``Pg(1)`` before
    the cost curves are evaluated.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 126.

    Returns
    -------
    float
        Total fuel cost in the units of the benchmark.
    """
    V, curr, _, _, Pg, _ = _dispatch(x)
    generation = Pg.copy()
    generation[0] = float(np.real(V[0] * np.conj(curr[0])))
    on_line = generation[_FUEL_BUSES]
    return float(np.sum(_FUEL_A + _FUEL_B * on_line + _FUEL_C * on_line**2))


def _loss_and_fuel(x: np.ndarray) -> float:
    """Return the fuel cost plus MATLAB's ``0.75*sum(Pg - P)`` term.

    ``Pg`` here is the full 30-bus generator vector after the slack-bus
    injection has been stored in ``Pg(1)``, and ``P`` is the constant load
    table, so the extra term mixes dispatch, load and slack generation exactly
    as the official code does.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 126.

    Returns
    -------
    float
        Combined objective value.
    """
    V, curr, _, _, Pg, _ = _dispatch(x)
    generation = Pg.copy()
    generation[0] = float(np.real(V[0] * np.conj(curr[0])))
    return _fuel_cost(x) + 0.75 * float(np.sum(generation - load_data("FunctionPS11_P.csv")))


@define(mixins=(_PowerFlowProblem,), name="Optimal power flow of the IEEE 30-bus system", bounds=_IEEE_BOUNDS, n_dims=126, n_cons=116, n_eq_cons=116, n_ineq_cons=0)
class _IEEEThirtyBusProblem(EngineerProblem):
    """Shared body of the three IEEE 30-bus optimal power flow problems.

    RC37-RC39 differ only in the objective: active power loss, fuel cost, or both.
    The decision vector holds the 29 complex load-bus voltages, the specified
    active and reactive powers of those buses, and the active and reactive
    dispatches of the generators at buses 2, 13, 22, 23 and 27.
    """

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 116 raw power-flow equalities of buses 2-30.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm, delP, delQ]`` for buses 2-30, in that order.
        """
        V, curr, Psp, Qsp, Pg, Qg = _dispatch(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        delP = Psp - Pg + load_data("FunctionPS11_P.csv")
        delQ = Qsp - Qg + load_data("FunctionPS11_Q.csv")
        return _stack_equalities(delIr[1:], delIm[1:], delP[1:], delQ[1:])


def _droop_controller_state(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Unpack the droop-controller decision vector, whose set-points are decisions too.

    Parameters
    ----------
    x : np.ndarray
        Decision vector of length 86.

    Returns
    -------
    tuple
        ``(V, Psp, Qsp, curr)``.
    """
    xs = np.asarray(x, dtype=float)
    return _droop_state(xs, _spread(xs[76:81], _DG_BUSES, _N38), _spread(xs[81:86], _DG_BUSES, _N38))


@define(mixins=(_PowerFlowProblem,), name="Optimal setting of droop controller in an islanded microgrid", bounds=_DROOP_BOUNDS, n_dims=86, n_cons=76, n_eq_cons=76, n_ineq_cons=0)
class _DroopControllerProblem(EngineerProblem):
    """Shared body of the two droop-controller problems (RC42, RC43).

    Identical to RC40 except that the five DG active powers and the five
    capacitor reactive powers become decisions (variables 77-86, bounded
    ``[0, 500]``), so the droop ``w = x[74]`` no longer cancels them.
    """

    def equalities(self, x: np.ndarray) -> np.ndarray:
        """Return the 76 raw current-injection equalities of all buses.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 86.

        Returns
        -------
        np.ndarray
            ``[delIr, delIm]`` concatenated over buses 1-38.
        """
        V, Psp, Qsp, curr = _droop_controller_state(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        return _stack_equalities(delIr, delIm)
