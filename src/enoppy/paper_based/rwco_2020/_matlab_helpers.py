"""Shared numeric helpers for the RWCO 2020 (CEC2020) benchmark suite.

Ported from the official MATLAB helper functions inside ``cec20_func.m``:
``OBJ11``, ``ybus``, ``function_fitness``, ``ConsBar10``, ``Cal_K_and_M`` and
``eigens``.
"""

from __future__ import annotations

from typing import Final

import numpy as np
from scipy.optimize import fminbound

from enoppy.functions import Static

# --- Generic helpers ------------------------------------------------------


def matlab_round(values: np.ndarray | float) -> np.ndarray | float:
    """Round half away from zero, matching MATLAB's scalar ``round``.

    Parameters
    ----------
    values : float or np.ndarray
        Value(s) to round.

    Returns
    -------
    float or np.ndarray
        Rounded value(s), same shape as the input.
    """
    arr = np.asarray(values, dtype=float)
    out = np.sign(arr) * np.floor(np.abs(arr) + 0.5)
    return float(out) if np.ndim(values) == 0 else out


# --- Robot gripper (RC24) -------------------------------------------------


def obj11(x: np.ndarray, n: int) -> float:
    """Auxiliary bounded 1-D minimization used by the robot-gripper objective.

    Port of ``OBJ11.m``; ``n == 1`` maximizes, ``n == 2`` negates.
    """
    a, b, c, e = float(x[0]), float(x[1]), float(x[2]), float(x[3])
    arm = float(x[5])  # link length l in the MATLAB source
    zmax = 99.9999
    p = 100.0
    sign = 1.0 if n == 1 else -1.0

    def fhd(z: float) -> float:
        r = arm - z
        s = np.sqrt(r * r + e * e)
        ang = np.arccos((a * a + r * r + e * e - b * b) / (2 * a * s)) + np.arccos((b * b + r * r + e * e - a * a) / (2 * b * s))
        den = 2 * c * np.cos(np.arccos((a * a + r * r + e * e - b * b) / (2 * a * s)) + np.arctan(e / r))
        return float(sign * p * b * np.sin(ang) / den)

    _, ff, _, _ = fminbound(fhd, 0.0, zmax, full_output=True, xtol=1e-6)
    return float(ff)


# --- Power-system helpers (RC34-RC44) -------------------------------------


def ybus(linedata: np.ndarray, f: float = 1.0) -> np.ndarray:
    """Bus admittance matrix from rows ``[from to r x b tap]``.

    Port of the ``ybus()`` helper in ``cec20_func.m``.
    """
    linedata = np.asarray(linedata, dtype=float).copy()
    linedata[:, 3] = linedata[:, 3] * f
    fb = linedata[:, 0].astype(int)
    tb = linedata[:, 1].astype(int)
    z = linedata[:, 2] + 1j * linedata[:, 3]
    y = 1.0 / z
    b = 1j * linedata[:, 4]
    a = linedata[:, 5]
    nb = int(max(fb.max(), tb.max()))
    nl = len(fb)
    Y = np.zeros((nb, nb), dtype=complex)
    for k in range(nl):
        Y[fb[k] - 1, tb[k] - 1] -= y[k] / a[k]
        Y[tb[k] - 1, fb[k] - 1] = Y[fb[k] - 1, tb[k] - 1]
    for m in range(1, nb + 1):
        for n in range(nl):
            if fb[n] == m:
                Y[m - 1, m - 1] += y[n] / (a[n] ** 2) + b[n]
            elif tb[n] == m:
                Y[m - 1, m - 1] += y[n] + b[n]
    return Y


# --- 10-bar truss (RC27) --------------------------------------------------

TRUSS_E = 6.98e10  # Young's elastic modulus (N/m^2)
TRUSS_RHO = 2770.0  # density (kg/m^3)
_TRUSS_GCOORD: Final[np.ndarray] = Static[[[18.288, 18.288, 9.144, 9.144, 0.0, 0.0], [9.144, 0.0, 9.144, 0.0, 9.144, 0.0]]]
_TRUSS_ELEMENT: Final[np.ndarray] = Static[[[3, 1, 4, 2, 3, 1, 4, 3, 2, 1], [5, 3, 6, 4, 4, 2, 5, 6, 3, 4]]]


def truss_weight(section: np.ndarray) -> float:
    """Total weight of a 10-bar truss with cross-sections ``section``."""
    weight = 0.0
    for i in range(_TRUSS_ELEMENT.shape[1]):
        nd = _TRUSS_ELEMENT[:, i] - 1
        x = _TRUSS_GCOORD[0, nd]
        y = _TRUSS_GCOORD[1, nd]
        le = np.sqrt((x[1] - x[0]) ** 2 + (y[1] - y[0]) ** 2)
        weight += TRUSS_RHO * le * section[i]
    return float(weight)


def _bar_length_and_cosines(gcoord: np.ndarray, nodes: np.ndarray) -> tuple[float, float, float]:
    x = gcoord[0, nodes - 1]
    y = gcoord[1, nodes - 1]
    le = float(np.sqrt((x[1] - x[0]) ** 2 + (y[1] - y[0]) ** 2))
    return le, (x[1] - x[0]) / le, (y[1] - y[0]) / le


def cal_k_and_m_2d(gcoord: np.ndarray, element: np.ndarray, A: np.ndarray, rho: float, E: float) -> tuple[np.ndarray, np.ndarray]:
    """Assemble global stiffness and lumped-mass matrices for a 2-D truss.

    Port of ``Cal_K_and_M`` with ``type = '2D'``.
    """
    nnode = gcoord.shape[1]
    sdof = 2 * nnode
    K = np.zeros((sdof, sdof))
    M = np.zeros((sdof, sdof))
    for iel in range(element.shape[1]):
        nd = element[:, iel]
        le, lij, mij = _bar_length_and_cosines(gcoord, nd)
        te = np.array([[lij, mij, 0.0, 0.0], [0.0, 0.0, lij, mij]])
        ke_local = A[iel] * E / le * np.array([[1.0, -1.0], [-1.0, 1.0]])
        ke = te.T @ ke_local @ te
        me = (
            rho
            * le
            * A[iel]
            / 6.0
            * np.array(
                [
                    [2.0, 0.0, 1.0, 0.0],
                    [0.0, 2.0, 0.0, 1.0],
                    [1.0, 0.0, 2.0, 0.0],
                    [0.0, 1.0, 0.0, 2.0],
                ]
            )
        )
        index = np.array([2 * nd[0] - 2, 2 * nd[0] - 1, 2 * nd[1] - 2, 2 * nd[1] - 1])
        K[np.ix_(index, index)] += ke
        M[np.ix_(index, index)] += me
    return K, M


def eigens(K: np.ndarray, M: np.ndarray, bcdof: list[int]) -> np.ndarray:
    """Smallest generalized eigenvalues of ``(K, M)`` after removing constrained DOFs.

    ``bcdof`` uses MATLAB numbering (1-based DOF indices). Port of
    ``eigens(K, M, b)`` with one output.
    """
    nd = K.shape[0]
    pdof = np.asarray(bcdof, dtype=int) - 1
    fdof = np.setdiff1d(np.arange(nd), pdof)
    Kf = K[np.ix_(fdof, fdof)]
    Mf = M[np.ix_(fdof, fdof)]
    vals = np.linalg.eigvals(np.linalg.solve(Mf, Kf))
    return np.sort(np.real(vals))


def cons_bar10(x: np.ndarray) -> np.ndarray:
    """Three natural-frequency constraints of the 10-bar truss (RC27)."""
    K, M = cal_k_and_m_2d(_TRUSS_GCOORD, _TRUSS_ELEMENT, np.asarray(x, dtype=float), TRUSS_RHO, TRUSS_E)
    M = M + np.eye(M.shape[0]) * 454.0  # non-structural mass
    bcdof = [(5 * 2 - 1), (5 * 2), (6 * 2 - 1), (6 * 2)]
    omega_2 = eigens(K, M, bcdof)
    freq = np.sqrt(np.abs(omega_2[:3])) / (2 * np.pi)
    limits = (7.0, 15.0, 20.0)
    return np.array([lim / f - 1.0 for lim, f in zip(limits, freq, strict=False)])
