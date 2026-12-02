"""RC26 — Four-Stage Gear Box Problem (RWCO 2020).

Minimizes a mass-like function of a four-stage gear train with 22 variables
(tooth counts, width and coordinate table indices), subject to 86
inequalities covering bending, contact, undercutting, envelopes and ratios.

Ported from ``cec20_func.m`` (``prob_k == 26``) of Kumar et al. (2020), Swarm and Evolutionary Computation 56:100693. Bounds from ``Cal_par.m``.
"""

from __future__ import annotations

from typing import Final

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL, RC_META, as_float


@define(name=RC_META[26][0], bounds=np.array([(6.51, 76.49)] * 8 + [(0.51, 4.49)] * 4 + [(0.51, 9.49)] * 10), n_dims=22, n_cons=86, n_ineq_cons=86, f_global=F_GLOBAL[26])
class FourStageGearBoxProblem(EngineerProblem):
    """Four-stage gear box problem. [x1, x2, ..., x22].

    All 22 variables are rounded. Variables 9-12 index the face widths
    ``Pvalue = [3.175, 5.715, 8.255, 12.7]`` and variables 13-22 index the
    coordinates ``XYvalue = [12.7, 25.4, ..., 114.3]``, both with MATLAB
    1-based indexing.
    """

    PVALUE: Final[np.ndarray] = Static[[3.175, 5.715, 8.255, 12.7]]
    XYVALUE: Final[np.ndarray] = Static[[12.7, 25.4, 38.1, 50.8, 63.5, 76.2, 88.9, 101.6, 114.3]]
    CRMIN: Final[float] = 1.4
    DMIN: Final[float] = 25.4
    PHI: Final[float] = 20 * np.pi / 180
    W: Final[float] = 55.9
    JR: Final[float] = 0.2
    KM: Final[float] = 1.6
    KO: Final[float] = 1.5
    LMAX: Final[int] = 127
    SIGMA_H: Final[int] = 3290
    SIGMA_N: Final[int] = 2090
    W1: Final[int] = 5000
    WMIN: Final[int] = 245
    WMAX: Final[int] = 255
    CP: Final[int] = 464

    def amend_position(self, x: np.ndarray, lb: np.ndarray | None = None, ub: np.ndarray | None = None) -> np.ndarray:
        """Round every variable and clamp the table indices into range."""
        x = np.round(as_float(x))
        x[8:12] = np.clip(x[8:12], 1, 4)
        x[12:22] = np.clip(x[12:22], 1, 9)
        return x

    def _gear_terms(self, x: np.ndarray) -> tuple[tuple[float, ...], tuple[float, ...], tuple[float, ...], tuple[float, float, float, float]]:
        """Unpack an amended solution into tooth counts, widths and coordinates."""
        Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4 = x[:8]
        b1 = self.PVALUE[int(x[8]) - 1]
        b2 = self.PVALUE[int(x[9]) - 1]
        b3 = self.PVALUE[int(x[10]) - 1]
        b4 = self.PVALUE[int(x[11]) - 1]
        xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4 = self.XYVALUE[x[12:22].astype(int) - 1]
        c1 = np.sqrt((xg1 - xp1) ** 2 + (yg1 - yp1) ** 2)
        c2 = np.sqrt((xg2 - xp1) ** 2 + (yg2 - yp1) ** 2)
        c3 = np.sqrt((xg3 - xp1) ** 2 + (yg3 - yp1) ** 2)
        c4 = np.sqrt((xg4 - xp1) ** 2 + (yg4 - yp1) ** 2)
        return (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), (xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4), (c1, c2, c3, c4)

    def objectives(self, x: np.ndarray) -> np.ndarray:
        """Compute the objective function value for the candidate solution."""
        (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), _, (c1, c2, c3, c4) = self._gear_terms(self.amend_position(x))
        f1 = (
            np.pi
            / 1000
            * (
                b1 * c1**2 * (Np1**2 + Ng1**2) / (Np1 + Ng1) ** 2
                + b2 * c2**2 * (Np2**2 + Ng2**2) / (Np2 + Ng2) ** 2
                + b3 * c3**2 * (Np3**2 + Ng3**2) / (Np3 + Ng3) ** 2
                + b4 * c4**2 * (Np4**2 + Ng4**2) / (Np4 + Ng4) ** 2
            )
        )
        return np.array([f1])

    def inequalities(self, x: np.ndarray) -> np.ndarray:
        """Compute the inequality constraint values (feasible means g(x) <= 0)."""
        (Np1, Ng1, Np2, Ng2, Np3, Ng3, Np4, Ng4), (b1, b2, b3, b4), coords, (c1, c2, c3, c4) = self._gear_terms(self.amend_position(x))
        xp1, xg1, xg2, xg3, xg4, yp1, yg1, yg2, yg3, yg4 = coords
        phi, W, JR, Km, Ko = self.PHI, self.W, self.JR, self.KM, self.KO
        sigma_N, sigma_H, Cp = self.SIGMA_N, self.SIGMA_H, self.CP
        bend_rhs = sigma_N * JR / (0.0167 * W * Ko * Km)
        cont_rhs = (sigma_H / Cp) ** 2 * (np.sin(phi) * np.cos(phi)) / (0.0334 * W * Ko * Km)
        ratio2 = Np1 * Np2 / (Ng1 * Ng2)
        ratio3 = Np1 * Np2 * Np3 / (Ng1 * Ng2 * Ng3)

        def root_load(n_p: float, n_g: float, b: float, c: float, front: float) -> tuple[float, float]:
            total = n_p + n_g
            pinion_bending = (front + 2 * c * n_p / total) * (total**2 / (4 * b * c**2 * n_p)) - bend_rhs
            surface_durability = (front + 2 * c * n_p / total) * (total**3 / (4 * b * c**2 * n_g * n_p**2)) - cont_rhs
            return pinion_bending, surface_durability

        def undercut(n_p: float, n_g: float) -> float:
            return float(
                self.CRMIN * np.pi * np.cos(phi)
                - n_p * np.sqrt(np.sin(phi) ** 2 / 4 + 1 / n_p + (1 / n_p) ** 2)
                - n_g * np.sqrt(np.sin(phi) ** 2 / 4 + 1 / n_g + (1 / n_g) ** 2)
                + np.sin(phi) * (n_p + n_g) / 2
            )

        stages = [
            (Np1, Ng1, b1, c1, 366000 / (np.pi * self.W1)),
            (Np2, Ng2, b2, c2, 366000 * (Np1 / Ng1) / (np.pi * self.W1)),
            (Np3, Ng3, b3, c3, 366000 * ratio2 / (np.pi * self.W1)),
            (Np4, Ng4, b4, c4, 366000 * ratio3 / (np.pi * self.W1)),
        ]
        gx = np.zeros(86)
        k = 0
        for n_p, n_g, b, c, front in stages:
            gx[k], gx[k + 1] = root_load(n_p, n_g, b, c, front)
            k += 2
        for n_p, n_g, *_ in stages:
            gx[k] = undercut(n_p, n_g)
            k += 1
        for n_p, n_g, _, c, *_ in stages:
            total = n_p + n_g
            gx[k] = self.DMIN - 2 * c * n_p / total
            gx[k + 1] = self.DMIN - 2 * c * n_g / total
            k += 2
        # pinion envelope: x then y, clearance (Np+2)*c/(Np+Ng) per stage
        pinion_clear = [(Np1 + 2) * c1 / (Np1 + Ng1), (Np2 + 2) * c2 / (Np2 + Ng2), (Np3 + 2) * c3 / (Np3 + Ng3), (Np4 + 2) * c4 / (Np4 + Ng4)]
        pinion_x = [xp1, xg2, xg3, xg4]
        pinion_y = [yp1, yg2, yg3, yg4]
        for vals, pos in ((pinion_clear, pinion_x), (pinion_clear, pinion_y)):
            for v, p in zip(vals, pos, strict=False):
                gx[k] = p + v - self.LMAX
                k += 1
        for vals, neg in ((pinion_clear, pinion_x), (pinion_clear, pinion_y)):
            for v, p in zip(vals, neg, strict=False):
                gx[k] = -p + v
                k += 1
        # gear envelope: x then y, clearance (Ng+2)*c/(Np+Ng) per stage
        gear_clear = [(Ng1 + 2) * c1 / (Np1 + Ng1), (Ng2 + 2) * c2 / (Np2 + Ng2), (Ng3 + 2) * c3 / (Np3 + Ng3), (Ng4 + 2) * c4 / (Np4 + Ng4)]
        gear_x = [xg1, xg2, xg3, xg4]
        gear_y = [yg1, yg2, yg3, yg4]
        for vals, pos in ((gear_clear, gear_x), (gear_clear, gear_y)):
            for v, p in zip(vals, pos, strict=False):
                gx[k] = p + v - self.LMAX
                k += 1
        for vals, neg in ((gear_clear, gear_x), (gear_clear, gear_y)):
            for v, p in zip(vals, neg, strict=False):
                gx[k] = -p + v
                k += 1
        # gear-tooth-interference polynomial constraints, one block per width choice
        sums = np.array([Np1 + Ng1, Np2 + Ng2, Np3 + Ng3, Np4 + Ng4], dtype=float)
        cs = np.array([c1, c2, c3, c4], dtype=float)
        bs = np.array([b1, b2, b3, b4], dtype=float)
        blocks = [
            (0.945, (5.715, 8.255, 12.70), -1.0),
            (0.646, (3.175, 8.255, 12.70), +1.0),
            (0.504, (3.175, 5.715, 12.70), -1.0),
            (0.0, (3.175, 5.715, 8.255), +1.0),
            (-1.812, (5.715, 8.255, 12.70), -1.0),
            (-0.945, (3.175, 8.255, 12.70), +1.0),
            (-0.646, (3.175, 5.715, 12.70), -1.0),
            (-0.504, (3.175, 5.715, 8.255), +1.0),
        ]
        for coef, roots, sign in blocks:
            for i in range(4):
                poly = np.prod(bs[i] - np.array(roots))
                # The official MATLAB block has two copy-paste quirks in the
                # -0.646 group: g79 uses (Np2+Ng3) and g80 uses (Np3+Ng4).
                su = sums[i]
                if coef == -0.646 and i == 2:
                    su = Np2 + Ng3
                elif coef == -0.646 and i == 3:
                    su = Np3 + Ng4
                gx[k] = sign * (coef * cs[i] - su) * poly
                k += 1
        ratio_total = (Np1 * Np2 * Np3 * Np4) / (Ng1 * Ng2 * Ng3 * Ng4)
        gx[k] = self.WMIN - self.W1 * ratio_total
        gx[k + 1] = -self.WMAX + self.W1 * ratio_total
        k += 2
        # MATLAB: g(g==inf)=1e6; g(g==-inf)=1e6; NaN is left alone by that guard
        gx[np.isinf(gx)] = 1e6
        assert k == 86, f"constraint count mismatch: {k}"
        return gx

    def constraints(self, x: np.ndarray) -> np.ndarray:
        """Compute the constraint vector for the candidate solution."""
        return np.atleast_1d(self.inequalities(x)).ravel()
