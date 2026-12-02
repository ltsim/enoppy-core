"""RC33 — Topology Optimization (RWCO 2020).

Minimizes the compliance of a half MBB beam on a 3x10 Q4 mesh over 30 element
densities; the "constraints" are the filtered sensitivity vector exactly as
the official evaluator returns it.

Ported from ``cec20_func.m`` (``prob_k == 33``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float

# --- Topology optimization (RC33) private FE helpers -------------------------

_TOPO_NELX = 3
_TOPO_NELY = 10
_TOPO_PENAL = 3


def _topo_lk() -> np.ndarray:
    """Element stiffness matrix of the bilinear Q4 element. Port of ``lk.m``."""
    E = 206000000.0
    nu = 0.3
    k = np.array(
        [
            1 / 2 - nu / 6,
            1 / 8 + nu / 8,
            -1 / 4 - nu / 12,
            -1 / 8 + 3 * nu / 8,
            -1 / 4 + nu / 12,
            -1 / 8 - nu / 8,
            nu / 6,
            1 / 8 - 3 * nu / 8,
        ]
    )
    return (
        E
        / (1 - nu**2)
        * np.array(
            [
                [k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7]],
                [k[1], k[0], k[7], k[6], k[5], k[4], k[3], k[2]],
                [k[2], k[7], k[0], k[5], k[6], k[3], k[4], k[1]],
                [k[3], k[6], k[5], k[0], k[7], k[2], k[1], k[4]],
                [k[4], k[5], k[6], k[7], k[0], k[1], k[2], k[3]],
                [k[5], k[4], k[3], k[2], k[1], k[0], k[7], k[6]],
                [k[6], k[3], k[4], k[1], k[2], k[7], k[0], k[5]],
                [k[7], k[2], k[1], k[4], k[3], k[6], k[5], k[0]],
            ]
        )
    )


def _topo_fe(nelx: int, nely: int, X: np.ndarray, penal: float) -> np.ndarray:
    """Half-MBB-beam FE solve. Port of ``FE(nelx, nely, x, penal)``.

    ``X`` is the ``(nely, nelx)`` density matrix; returns the displacement
    vector ``U`` of length ``2*(nelx+1)*(nely+1)``.
    """
    KE = _topo_lk()
    ndof = 2 * (nelx + 1) * (nely + 1)
    K = np.zeros((ndof, ndof))
    F = np.zeros(ndof)
    U = np.zeros(ndof)
    for elx in range(1, nelx + 1):
        for ely in range(1, nely + 1):
            n1 = (nely + 1) * (elx - 1) + ely
            n2 = (nely + 1) * elx + ely
            edof = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
            K[np.ix_(edof, edof)] += X[ely - 1, elx - 1] ** penal * KE
    F[-1] = -10000
    fixeddofs = np.arange(2 * (nely + 1))
    freedofs = np.setdiff1d(np.arange(ndof), fixeddofs)
    U[freedofs] = np.linalg.solve(K[np.ix_(freedofs, freedofs)], F[freedofs])
    U[fixeddofs] = 0
    return U


def _topo_check(nelx: int, nely: int, rmin: float, X: np.ndarray, dc: np.ndarray) -> np.ndarray:
    """Mesh-independency filter of the sensitivities. Port of ``check(...)``."""
    dcn = np.zeros((nely, nelx))
    for i in range(1, nelx + 1):
        for j in range(1, nely + 1):
            total = 0.0
            for k in range(max(i - int(np.floor(rmin)), 1), min(i + int(np.floor(rmin)), nelx) + 1):
                for m in range(max(j - int(np.floor(rmin)), 1), min(j + int(np.floor(rmin)), nely) + 1):
                    fac = rmin - np.sqrt((i - k) ** 2 + (j - m) ** 2)
                    total += max(0.0, fac)
                    dcn[j - 1, i - 1] += max(0.0, fac) * X[m - 1, k - 1] * dc[m - 1, k - 1]
            dcn[j - 1, i - 1] = dcn[j - 1, i - 1] / (X[j - 1, i - 1] * total)
    return dcn


@define(name=RC_META[33][0], bounds=np.array([(0.001, 1.0)] * 30), n_dims=30, n_cons=30, n_ineq_cons=30, f_global=F_GLOBAL[33])
class TopologyOptimizationProblem(EngineerProblem):
    """Topology optimization (half MBB beam, 3x10 Q4 mesh). [x1, ..., x30].

    The objective is the compliance ``c``; the "constraints" are the filtered
    sensitivity vector ``dc(1:end)`` exactly as the official evaluator returns
    it (this makes the benchmark strongly penalized away from the reported
    optimum — that is the published formulation).
    """

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the compliance objective for the density vector."""
        x = as_float(x)
        X = x.reshape((_TOPO_NELX, _TOPO_NELY)).T
        with np.errstate(all="ignore"):
            U = _topo_fe(_TOPO_NELX, _TOPO_NELY, X, _TOPO_PENAL)
            KE = _topo_lk()
        c = 0.0
        for elx in range(1, _TOPO_NELX + 1):
            for ely in range(1, _TOPO_NELY + 1):
                n1 = (_TOPO_NELY + 1) * (elx - 1) + ely
                n2 = (_TOPO_NELY + 1) * elx + ely
                idx = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
                Ue = U[idx]
                c += X[ely - 1, elx - 1] ** _TOPO_PENAL * (Ue @ KE @ Ue)
        return np.array([c])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the filtered sensitivity vector returned as g by the evaluator."""
        x = as_float(x)
        X = x.reshape((_TOPO_NELX, _TOPO_NELY)).T
        U = _topo_fe(_TOPO_NELX, _TOPO_NELY, X, _TOPO_PENAL)
        KE = _topo_lk()
        dc = np.zeros((_TOPO_NELY, _TOPO_NELX))
        for elx in range(1, _TOPO_NELX + 1):
            for ely in range(1, _TOPO_NELY + 1):
                n1 = (_TOPO_NELY + 1) * (elx - 1) + ely
                n2 = (_TOPO_NELY + 1) * elx + ely
                idx = np.array([2 * n1 - 1, 2 * n1, 2 * n2 - 1, 2 * n2, 2 * n2 + 1, 2 * n2 + 2, 2 * n1 + 1, 2 * n1 + 2]) - 1
                Ue = U[idx]
                dc[ely - 1, elx - 1] = -_TOPO_PENAL * X[ely - 1, elx - 1] ** (_TOPO_PENAL - 1) * (Ue @ KE @ Ue)
        dcn = _topo_check(_TOPO_NELX, _TOPO_NELY, 1.5, X, dc)
        return np.asarray(dcn, dtype=float).ravel()

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
