"""Power system optimization problems from the RWCO 2020 test suite.

Ported from the official MATLAB code of Kumar et al. (2020):

    Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S.
    *A test-suite of non-convex constrained optimization problems from the
    real-world and some baseline results.* Swarm and Evolutionary Computation,
    56, 100693. DOI: 10.1016/j.swevo.2020.100693

Source: https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation
(``cec20_func.m`` blocks ``prob_k == 34`` ... ``prob_k == 44``, RC34-RC44).

The eleven problems share one piece of machinery: a power-flow residual built
from a bus admittance matrix ``Y = G + 1j*B`` and a per-bus complex power
balance. The MATLAB evaluator repeats those ~30 lines once per problem; here
they live in :func:`_power_flow_residuals` and its small helpers. Following the
competition rule, every equality ``h(x) = 0`` is reported through
``get_cons`` as ``|h(x)| - epsilon <= 0`` with ``epsilon = 1e-4``.

Known quirks of the official code, reproduced faithfully and documented at the
respective classes: RC35 ignores its ``FunctionPS2_Q.txt`` load magnitudes,
RC38/RC39 add the slack-bus generation to the generator vector after computing
the current injections, RC42/RC43 multiply the line reactances by a droop
variable bounded at 500, and RC44's pair-wise separation loop drops the last
turbine, yielding 91 of the 105 distance constraints it describes.
"""

from __future__ import annotations

import functools
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

from enoppy.engineer import Engineer

from ._common import F_GLOBAL, equality_as_inequality, load_data
from ._matlab_helpers import ybus

# --- Shared data tables (MATLAB ``persistent G B P Q L``) -------------------


@functools.cache
def _table(name: str) -> np.ndarray:
    """Load one power-system input table lazily and cache it.

    Parameters
    ----------
    name : str
        File name inside the package ``data`` directory, e.g.
        ``"FunctionPS2_G.txt"``.

    Returns
    -------
    np.ndarray
        The table exactly as MATLAB's ``load`` would return it.
    """
    return load_data(name)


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
    return _table(f"{prefix}_G.txt") + 1j * _table(f"{prefix}_B.txt")


#: Distribution buses hosting the five DG units / capacitors of the 38-bus network.
_DG_BUSES = np.array([34, 35, 36, 37, 38], dtype=int) - 1

#: Generator buses of the IEEE 30-bus network (RC37-RC39), MATLAB numbering.
_GEN_BUSES = np.array([2, 13, 22, 23, 27], dtype=int) - 1

#: All six generator buses used by the fuel-cost objective (RC38-RC39), MATLAB numbering.
_FUEL_BUSES = np.array([1, 2, 13, 22, 23, 27], dtype=int) - 1

#: Fuel-cost coefficients ``a1, b1, c1`` of MATLAB ``prob_k == 38``.
_FUEL_A = np.zeros(6)
_FUEL_B = np.array([2.0, 1.75, 1.0, 3.25, 3.0, 3.0])
_FUEL_C = np.array([0.02, 0.0175, 0.0625, 0.00834, 0.025, 0.0025])

#: Fixed DG dispatch of the grid-connected microgrid (RC41).
_RC41_PDG = 0.2
_RC41_QDG = 0.18

#: Droop denominators of the islanded microgrid (RC40): ``Pc = 1/m_dc``, ``Qc = 1/R_dc``.
_RC40_PC = 1.0 / np.array([5.102e-03, 1.502e-03, 4.506e-03, 2.253e-03, 2.253e-03])
_RC40_QC = 1.0 / np.array([0.05, 0.03, 0.05, 0.01, 0.10])

#: Complex rotations of the three transformer phases of the unbalanced network (RC34).
_PHASE_B = np.exp(1j * 4 * np.pi / 3)
_PHASE_C = np.exp(1j * 2 * np.pi / 3)

#: Number of buses of each network (the slack bus is bus 1, excluded from ``h`` where MATLAB does so).
_N30 = 30
_N38 = 38


#: DG buses of the 30-bus unbalanced network (RC34).
_DG_BUSES_30 = np.array([9, 16, 21, 24, 30], dtype=int) - 1


#: Bounds of the IEEE 30-bus optimal power flows RC37-RC39: normalized variables except the
#: ten generator dispatches, which MATLAB puts in ``[0, 1]`` via ``xmin37(117:126) = 0``.
_IEEE_BOUNDS = np.array([(-1.0, 1.0)] * 126)
_IEEE_BOUNDS[116:126, 0] = 0.0

#: Bounds of the droop-controller problems RC42/RC43: normalized voltages, droop/slack in
#: ``[0, 2]`` (MATLAB ``xmin42(75:76)``/``xmax42(75:76)``) and gains in ``[0, 500]``.
_DROOP_BOUNDS = np.vstack([np.array([(-1.0, 1.0)] * 74), np.array([(0.0, 2.0)] * 2), np.array([(0.0, 500.0)] * 10)])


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
        The ``38 x 6`` table ``FunctionPS2_P.txt`` or ``FunctionPS2_Q.txt``.
    """
    return _table(f"FunctionPS2_{kind}.txt")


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


def _slice(vector: np.ndarray, start: int) -> np.ndarray:
    """Drop the leading entries MATLAB excludes from ``h`` (the slack bus rows).

    Parameters
    ----------
    vector : np.ndarray
        Full bus vector.
    start : int
        Zero-based index of the first retained entry.

    Returns
    -------
    np.ndarray
        ``vector[start:]``.
    """
    return np.asarray(vector)[start:]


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


@functools.cache
def _microgrid_lines() -> np.ndarray:
    """Return the microgrid line table ``FunctionPS14_linedata.txt``.

    Returns
    -------
    np.ndarray
        The ``37 x 6`` line data used by MATLAB's ``L``.
    """
    return _table("FunctionPS14_linedata.txt")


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
    return ybus(_microgrid_lines(), float(w))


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


# --- Wind farm layout (RC44): constants of the MATLAB block, verbatim -------
#: Sector width in degrees; ``interval_num = fix(360 / interval)`` gives 24 sectors.
_WF_INTERVAL = 15.0
_WF_INTERVAL_NUM = int(360 // _WF_INTERVAL)
_WF_CUT_IN = 3.5
_WF_RATED = 14.0
_WF_CUT_OUT = 25.0
_WF_RADIUS = 40.0
#: Thrust coefficient and the resulting wake deficit amplitude ``a = 1 - sqrt(1 - CT)``.
_WF_CT = 0.8
_WF_A = 1.0 - np.sqrt(1.0 - _WF_CT)
_WF_KAPPA = 0.01
_WF_TURBINES = 15
#: Weibull shape ``k`` of every sector: MATLAB assigns ``k(1:interval_num) = 2``.
_WF_WEIBULL_K = 2.0
_WF_SPEED_STEP = 0.3
#: Wind-speed bins between cut-in and rated speed (MATLAB ``n_ws = (rated - cut_in) / 0.3``).
_WF_N_WS = int((_WF_RATED - _WF_CUT_IN) / _WF_SPEED_STEP)
_WF_CATEGORIES = np.array([7, 5, 5, 5, 5, 4, 5, 6, 7, 7, 8, 9.5, 10, 8.5, 8.5, 6.5, 4.6, 2.6, 8, 5, 6.4, 5.2, 4.5, 3.9], dtype=float)
_WF_FREQUENCIES = np.array(
    [
        0.0003,
        0.0072,
        0.0237,
        0.0242,
        0.0222,
        0.0301,
        0.0397,
        0.0268,
        0.0626,
        0.0801,
        0.1025,
        0.1445,
        0.1909,
        0.1162,
        0.0793,
        0.0082,
        0.0041,
        0.0008,
        0.0010,
        0.0005,
        0.0013,
        0.0031,
        0.0085,
        0.0222,
    ],
    dtype=float,
)
_WF_J = np.arange(1, _WF_N_WS + 1, dtype=float)
_WF_V1 = _WF_CUT_IN + (_WF_J - 1) * _WF_SPEED_STEP
_WF_V2 = _WF_CUT_IN + _WF_J * _WF_SPEED_STEP
_WF_CURVE = 1500.0 * np.exp((_WF_V1 + _WF_V2) / 2.0 - 7.5) / (5.0 + np.exp((_WF_V1 + _WF_V2) / 2.0 - 7.5))


def _wind_wake_deficit(coordinate: np.ndarray) -> np.ndarray:
    """Compute the expected turbine outputs for every direction sector, MATLAB ``Fitness(..., 'origin')``.

    For each of the 24 sectors (centred on ``(i - 0.5) * 15`` degrees) the deficit
    of every turbine is the
    root-sum-square of the velocity deficits cast onto it by all upstream
    turbines (Jensen's model), and its output is integrated over the wind-speed
    bins of that sector.

    Parameters
    ----------
    coordinate : np.ndarray
        Flat ``[x1, y1, x2, y2, ...]`` layout of the 15 turbines.

    Returns
    -------
    np.ndarray
        Energy produced per direction sector, summed over the turbines.
    """
    xs = np.asarray(coordinate, dtype=float)[0::2]
    ys = np.asarray(coordinate, dtype=float)[1::2]
    different = ~np.eye(_WF_TURBINES, dtype=bool)
    total = np.zeros(len(_WF_CATEGORIES), dtype=float)
    for i in range(_WF_INTERVAL_NUM):
        theta = np.radians((i + 0.5) * _WF_INTERVAL)
        cos_t, sin_t = np.cos(theta), np.sin(theta)
        tijx = xs[None, :] - xs[:, None]
        tijy = ys[None, :] - ys[:, None]
        dij = cos_t * tijx + sin_t * tijy
        lij = np.sqrt(np.maximum(tijx**2 + tijy**2 - dij**2, 0.0))
        affected = different & (dij > 0.0) & (dij * _WF_KAPPA + _WF_RADIUS > lij - _WF_RADIUS)
        den = np.where(affected, 1.0 + _WF_KAPPA * dij / _WF_RADIUS, 1.0)
        deficit = np.where(affected, _WF_A / den**2, 0.0)
        vel_def = np.sqrt(np.sum(deficit**2, axis=1))
        interval_c = _WF_CATEGORIES[i] * (1.0 - vel_def)
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            weibull = np.exp(-((_WF_V1[None, :] / interval_c[:, None]) ** _WF_WEIBULL_K)) - np.exp(-((_WF_V2[None, :] / interval_c[:, None]) ** _WF_WEIBULL_K))
            rated = np.exp(-((_WF_RATED / interval_c) ** _WF_WEIBULL_K)) - np.exp(-((_WF_CUT_OUT / interval_c) ** _WF_WEIBULL_K))
        total[i] = float(np.nansum(_WF_CURVE[None, :] * weibull) + np.nansum(1500.0 * rated))
    return total


def _wind_farm_objective(x: np.ndarray) -> float:
    """Negative expected farm power ``-sum_i fre(i) * sum_j power_ij`` (MATLAB RC44).

    Parameters
    ----------
    x : np.ndarray
        Turbine coordinates in metres, interleaved ``[x1, y1, x2, y2, ...]``.

    Returns
    -------
    float
        The objective value (minimizing it maximizes production).
    """
    return float(-np.dot(_WF_FREQUENCIES, _wind_wake_deficit(x)))


def _wind_farm_separations(x: np.ndarray) -> np.ndarray:
    """Pair-wise minimum-distance violations of the wind farm layout.

    Reproduces the two nested MATLAB loops literally, including their off-by-one
    upper bound ``for j = (i+1):(0.5*D)-1``, which never pairs the last turbine
    with any other one; only 91 of the 105 distances are therefore checked.

    Parameters
    ----------
    x : np.ndarray
        Turbine coordinates in metres, interleaved ``[x1, y1, x2, y2, ...]``.

    Returns
    -------
    np.ndarray
        91 values ``5*R - distance``, feasible when ``<= 0``.
    """
    coords = np.asarray(x, dtype=float)
    xs = coords[0::2]
    ys = coords[1::2]
    n_pairs = _WF_TURBINES
    values = [5.0 * _WF_RADIUS - np.hypot(xs[i] - xs[j], ys[i] - ys[j]) for i in range(n_pairs) for j in range(i + 1, n_pairs - 1)]
    return np.array(values, dtype=float)


class _PowerFlowProblem(Engineer):
    """Shared plumbing of the constrained power-system problems (RC34-RC44).

    Subclasses supply their raw equality residuals in :meth:`get_eq_cons` and,
    when they have any, their raw inequality residuals in :meth:`get_ineq_cons`.
    The competition folding ``|h| - epsilon`` and the penalized evaluation are
    inherited unchanged. Problems without equalities, i.e. RC44, simply do not
    override :meth:`get_eq_cons`.
    """

    name = "Power system optimization problem"

    def get_ineq_cons(self, x: np.ndarray) -> np.ndarray:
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

    def get_cons(self, x: np.ndarray) -> np.ndarray:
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
        gx = np.atleast_1d(np.asarray(self.get_ineq_cons(x), dtype=float)).ravel()
        hx = equality_as_inequality(self.get_eq_cons(x), self.epsilon)
        if hx.size:
            gx = np.concatenate([gx, hx])
        return gx

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate solution.

        Parameters
        ----------
        x : np.ndarray
            Decision vector within the problem bounds.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))


class OptimalSizingSinglePhaseDGPhaseBalancingProblem(_PowerFlowProblem):
    """Optimal sizing of single-phase DGs for phase balancing (RC34).

    On a 30-bus unbalanced four-wire network the decision vector holds the 27
    complex load-bus voltages, the specified active and reactive powers of those
    buses, and the active and reactive outputs of the five single-phase DGs at
    buses 9, 16, 21, 24 and 30. The objective is the magnitude imbalance of the
    neutral and ``a``-phase currents at the main transformer, and the 108
    equalities are the real/imaginary current injections and the active/reactive
    power mismatches of buses 4-30.
    """

    name = "Optimal Sizing of Single Phase DG with Reactive Power Support for Phase Balancing at Main Transformer/Grid"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC34: 118 normalized variables, 108 equalities, no inequalities."""
        super().__init__(n_dims=118, n_objs=1, n_cons=108, n_eq_cons=108, n_ineq_cons=0, bounds=np.array([(-1.0, 1.0)] * 118), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[34]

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

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        delP = Psp - Pdg - _table("FunctionPS1_P.txt")
        delQ = Qsp - Qdg - _table("FunctionPS1_Q.txt")
        return _stack_equalities(_slice(delIr, 3), _slice(delIm, 3), _slice(delP, 3), _slice(delQ, 3))


class OptimalSizingDGActivePowerLossProblem(_PowerFlowProblem):
    """Optimal sizing of distributed generation for active power loss (RC35).

    A 38-bus radial distribution network with five DG units at buses 34-38 and
    voltage-dependent ZIP loads. The objective is total active power loss, i.e.
    the slack-bus injection plus the specified bus powers; the 148 equalities are
    the current-injection and power-mismatch equations of buses 2-38.

    Note that the official MATLAB block comments out ``Qdg`` and builds the
    reactive-power mismatch as ``Qsp + load``, without subtracting any DG
    reactive output, even though ``FunctionPS2_Q.txt`` is loaded. That is
    reproduced here verbatim.
    """

    name = "Optimal Sizing of Distributed Generation for Active Power Loss Minimization"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC35: 153 normalized variables, 148 equalities, no inequalities."""
        super().__init__(n_dims=153, n_objs=1, n_cons=148, n_eq_cons=148, n_ineq_cons=0, bounds=np.array([(-1.0, 1.0)] * 153), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[35]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        return _stack_equalities(_slice(delIr, 1), _slice(delIm, 1), _slice(delP, 1), _slice(delQ, 1))


class OptimalSizingDGCapacitorsReactivePowerLossProblem(_PowerFlowProblem):
    """Optimal sizing of DGs and capacitors for reactive power loss (RC36).

    Same 38-bus network and decision layout as RC35 with ten extra variables for
    the reactive output of the five DG units (i.e. the capacitor banks). The
    objective averages the active and the reactive power loss.
    """

    name = "Optimal Sizing of Distributed Generation (DG) and Capacitors for Reactive Power Loss Minimization"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC36: 158 normalized variables, 148 equalities, no inequalities."""
        super().__init__(n_dims=158, n_objs=1, n_cons=148, n_eq_cons=148, n_ineq_cons=0, bounds=np.array([(-1.0, 1.0)] * 158), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[36]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        return _stack_equalities(_slice(delIr, 1), _slice(delIm, 1), _slice(delP, 1), _slice(delQ, 1))


class _IEEEThirtyBusProblem(_PowerFlowProblem):
    """Shared body of the three IEEE 30-bus optimal power flow problems.

    RC37-RC39 differ only in the objective: active power loss, fuel cost, or both.
    The decision vector holds the 29 complex load-bus voltages, the specified
    active and reactive powers of those buses, and the active and reactive
    dispatches of the generators at buses 2, 13, 22, 23 and 27.
    """

    name = "Optimal power flow of the IEEE 30-bus system"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        n_dims: int | None = None,
        n_objs: int = 1,
        n_cons: int = 0,
        n_eq_cons: int = -1,
        n_ineq_cons: int = -1,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize the shared 30-bus body: 126 variables, 116 equalities, no inequalities."""
        super().__init__(n_dims=126, n_objs=1, n_cons=116, n_eq_cons=116, n_ineq_cons=0, bounds=(_IEEE_BOUNDS.copy()), epsilon=10 ** (-4), f_penalty=f_penalty)

    def _dispatch(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        V, curr, Psp, Qsp, Pg, Qg = self._dispatch(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        delP = Psp - Pg + _table("FunctionPS11_P.txt")
        delQ = Qsp - Qg + _table("FunctionPS11_Q.txt")
        return _stack_equalities(_slice(delIr, 1), _slice(delIm, 1), _slice(delP, 1), _slice(delQ, 1))

    def _active_power_loss(self, x: np.ndarray) -> float:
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
        V, curr, Psp = self._dispatch(x)[:3]
        return float(np.real(V[0] * np.conj(curr[0]))) + float(np.sum(Psp[1:_N30]))

    def _fuel_cost(self, x: np.ndarray) -> float:
        """Return the quadratic fuel cost summed over the six generator buses.

        Following MATLAB, the slack-bus injection is written into ``Pg(1)``
        before the cost curves are evaluated.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        float
            Total fuel cost in the units of the benchmark.
        """
        V, curr, _, _, Pg, _ = self._dispatch(x)
        generation = Pg.copy()
        generation[0] = float(np.real(V[0] * np.conj(curr[0])))
        on_line = generation[_FUEL_BUSES]
        return float(np.sum(_FUEL_A + _FUEL_B * on_line + _FUEL_C * on_line**2))

    def _loss_and_fuel(self, x: np.ndarray) -> float:
        """Return the fuel cost plus MATLAB's ``0.75*sum(Pg - P)`` term.

        ``Pg`` here is the full 30-bus generator vector after the slack-bus
        injection has been stored in ``Pg(1)``, and ``P`` is the constant load
        table, so the extra term mixes dispatch, load and slack generation
        exactly as the official code does.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 126.

        Returns
        -------
        float
            Combined objective value.
        """
        V, curr, _, _, Pg, _ = self._dispatch(x)
        generation = Pg.copy()
        generation[0] = float(np.real(V[0] * np.conj(curr[0])))
        return self._fuel_cost(x) + 0.75 * float(np.sum(generation - _table("FunctionPS11_P.txt")))


class OptimalPowerFlowActivePowerLossProblem(_IEEEThirtyBusProblem):
    """Optimal power flow minimizing active power loss (RC37)."""

    name = "Optimal Power Flow (Minimization of Active Power Loss)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC37: 126 variables (generator dispatches in ``[0, 1]``), 116 equalities."""
        super().__init__(n_dims=126, n_objs=1, n_cons=116, n_eq_cons=116, n_ineq_cons=0, bounds=(_IEEE_BOUNDS.copy()), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[37]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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
        f1 = self._active_power_loss(x)
        return np.array([f1])


class OptimalPowerFlowFuelCostProblem(_IEEEThirtyBusProblem):
    """Optimal power flow minimizing fuel cost (RC38)."""

    name = "Optimal Power Flow (Minimization of Fuel Cost)"

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC38 and set its published best-known objective value."""
        super().__init__(f_penalty=f_penalty)
        self.f_global = F_GLOBAL[38]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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
        return np.array([self._fuel_cost(x)])


class OptimalPowerFlowLossAndFuelCostProblem(_IEEEThirtyBusProblem):
    """Optimal power flow minimizing active power loss and fuel cost (RC39).

    MATLAB adds ``0.75*sum(Pg - P)`` to the fuel cost of RC38. There ``Pg`` is
    the full 30-bus generator vector *after* the slack-bus injection has been
    written into ``Pg(1)``, and ``P`` is the constant load table, so the extra
    term mixes dispatch, load and slack generation exactly as the official code
    does.
    """

    name = "Optimal Power Flow (Minimization of Active Power Loss and Fuel Cost)"

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC39 and set its published best-known objective value."""
        super().__init__(f_penalty=f_penalty)
        self.f_global = F_GLOBAL[39]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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
        f1 = self._loss_and_fuel(x)
        return np.array([f1])


class MicrogridPowerFlowIslandedProblem(_PowerFlowProblem):
    """Microgrid power flow of the islanded case (RC40).

    The 38-bus microgrid admittance matrix is rebuilt from
    ``FunctionPS14_linedata.txt`` at every evaluation because the frequency droop
    ``w = x[74]`` scales the line reactances inside ``ybus``. The objective is the
    squared power-mismatch residual, i.e. solving the power flow as a
    least-squares problem; the 76 equalities are the current-injection mismatches
    of all buses.
    """

    name = "Microgrid Power Flow (Islanded Case)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC40: 76 variables (droop in ``[0, 2]``), 76 equalities, no inequalities."""
        super().__init__(
            n_dims=76,
            n_objs=1,
            n_cons=76,
            n_eq_cons=76,
            n_ineq_cons=0,
            bounds=np.vstack([np.array([(-1.0, 1.0)] * 74), np.array([(0.0, 2.0)] * 2)]),
            epsilon=10 ** (-4),
            f_penalty=f_penalty,
        )
        self.f_global = F_GLOBAL[40]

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

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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


class MicrogridPowerFlowGridConnectedProblem(_PowerFlowProblem):
    """Microgrid power flow of the grid-connected case (RC41).

    The same 38-bus microgrid, now fed by the utility at bus 1 with fixed DG and
    capacitor outputs (0.2 and 0.18 per unit at buses 34-38). Only the 37 complex
    bus voltages are decisions; the objective is again the squared power
    mismatch, restricted to buses 2-38, against the 74 current-injection
    equalities of those buses.
    """

    name = "Microgrid Power Flow (Grid-Connected Case)"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC41: 74 normalized variables, 74 equalities, no inequalities."""
        super().__init__(n_dims=74, n_objs=1, n_cons=74, n_eq_cons=74, n_ineq_cons=0, bounds=np.array([(-1.0, 1.0)] * 74), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[41]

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

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        return _stack_equalities(_slice(delIr, 1), _slice(delIm, 1))


class _DroopControllerProblem(_PowerFlowProblem):
    """Shared body of the two droop-controller problems (RC42, RC43).

    Identical to RC40 except that the five DG active powers and the five
    capacitor reactive powers become decisions (variables 77-86, bounded
    ``[0, 500]``), so the droop ``w = x[74]`` no longer cancels them.
    """

    name = "Optimal setting of droop controller in an islanded microgrid"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        n_dims: int | None = None,
        n_objs: int = 1,
        n_cons: int = 0,
        n_eq_cons: int = -1,
        n_ineq_cons: int = -1,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize the shared droop-controller state: 86 variables, 76 equalities."""
        super().__init__(n_dims=86, n_objs=1, n_cons=76, n_eq_cons=76, n_ineq_cons=0, bounds=(_DROOP_BOUNDS.copy()), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[42]

    def _state(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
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

    def get_eq_cons(self, x: np.ndarray) -> np.ndarray:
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
        V, Psp, Qsp, curr = self._state(x)
        delIr, delIm = _current_residuals_from_currents(curr, Psp, Qsp, V)
        return _stack_equalities(delIr, delIm)


class OptimalDroopControllerActivePowerLossProblem(_DroopControllerProblem):
    """Optimal droop controller settings minimizing active power loss (RC42)."""

    name = "Optimal Setting of Droop Controller for Minimization of Active Power Loss in Islanded Microgrids"

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC42 and set its published best-known objective value."""
        super().__init__(f_penalty=f_penalty)
        self.f_global = F_GLOBAL[42]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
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
        _, Psp, _, _ = self._state(x)
        return np.array([float(np.sum(Psp))])


class OptimalDroopControllerReactivePowerLossProblem(_DroopControllerProblem):
    """Optimal droop controller settings minimizing reactive power loss (RC43)."""

    name = "Optimal Setting of Droop Controller for Minimization of Reactive Power Loss in Islanded Microgrids"

    def __init__(self, f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        """Initialize RC43 and set its published best-known objective value."""
        super().__init__(f_penalty=f_penalty)
        self.f_global = F_GLOBAL[43]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return half the sum of specified reactive and active power.

        Parameters
        ----------
        x : np.ndarray
            Decision vector of length 86.

        Returns
        -------
        np.ndarray
            Single-element objective vector ``0.5*(sum(Qsp) + sum(Psp))``.
        """
        _, Psp, Qsp, _ = self._state(x)
        return np.array([0.5 * (float(np.sum(Qsp)) + float(np.sum(Psp)))])


class WindFarmLayoutProblem(Engineer):
    """Wind farm layout optimization (RC44).

    Fifteen turbines of rotor radius 40 m are placed inside the square
    ``[40, 1960]^2`` by giving their coordinates directly. Minimizing the
    objective maximizes the expected annual production under a 24-sector Weibull
    wind rose with Jensen wake deficits. The inequalities are the pairwise
    minimum-separation requirements; there are no equalities, so ``get_cons``
    returns the raw inequalities.

    Two faithful reproductions of official-code quirks: the double loop that
    builds them runs ``for j = (i+1):(0.5*D)-1``, so turbine 15 is never checked
    against any other one and only 91 of the 105 separations appear; and the
    constants ``H``, ``X``, ``Y`` and ``minDistance`` of the MATLAB block are
    unused and therefore not ported.
    """

    name = "Wind Farm Layout Problem"

    def __init__(
        self,
        f_penalty: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
        *,
        bounds: Sequence[tuple[float, float]] | np.ndarray | None = None,
        epsilon: float = 1e-8,
    ) -> None:
        """Initialize RC44: 30 coordinates in ``[40, 1960]``, 91 inequalities."""
        super().__init__(n_dims=30, n_objs=1, n_cons=91, n_eq_cons=0, n_ineq_cons=91, bounds=np.array([(40.0, 1960.0)] * 30), epsilon=10 ** (-4), f_penalty=f_penalty)
        self.f_global = F_GLOBAL[44]

    def get_objs(self, x: np.ndarray) -> np.ndarray:
        """Return the negative expected farm power.

        Parameters
        ----------
        x : np.ndarray
            Turbine coordinates in metres, interleaved ``[x1, y1, ...]``.

        Returns
        -------
        np.ndarray
            Single-element objective vector.
        """
        return np.array([_wind_farm_objective(x)])

    def get_cons(self, x: np.ndarray) -> np.ndarray:
        """Return the 91 pairwise separation violations ``5*R - distance``.

        Parameters
        ----------
        x : np.ndarray
            Turbine coordinates in metres, interleaved ``[x1, y1, ...]``.

        Returns
        -------
        np.ndarray
            Inequality values, feasible when ``<= 0``.
        """
        return _wind_farm_separations(x)

    def evaluate(self, x: np.ndarray) -> np.ndarray:
        """Evaluate penalized fitness for a candidate layout.

        Parameters
        ----------
        x : np.ndarray
            Turbine coordinates in metres, interleaved ``[x1, y1, ...]``.

        Returns
        -------
        np.ndarray
            Penalized objective values.
        """
        self.n_fe += 1
        self.check_solution(x)
        return self.f_penalty(self.get_objs(x), self.get_cons(x))
