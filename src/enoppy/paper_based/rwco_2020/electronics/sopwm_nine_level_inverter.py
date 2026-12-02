"""RC48 — SOPWM for 9-Level Inverters (RWCO 2020).

Weighted harmonic distortion of a synchronous optimal PWM (SOPWM) staircase
inverter over 30 switching angles; differs from the shared base only in sign
pattern, modulation index, objective scaling and equality right-hand side.

Ported from ``cec20_func.m`` (``prob_k == 48``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693.
"""

from __future__ import annotations

from typing import ClassVar

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._sopwm import _SOPWMInverterProblem


@define(mixins=(_SOPWMInverterProblem,), name="SOPWM for 9-Level Inverters", f_global=F_GLOBAL[48])
class SOPWMNineLevelInverterProblem(EngineerProblem):
    """Synchronous optimal PWM for a 9-level inverter (RC48).

    Minimizes the weighted harmonic distortion of the switched waveform over
    30 switching angles in ``[0, 90]`` degrees, with the nine-level sign
    pattern ``s``, objective scale ``1/4`` and the fundamental-frequency
    equality ``sum(s .* cos(x*pi/180)) = 4 * m`` with ``m = 0.32``.
    """

    DIMS: ClassVar[int] = 30
    SIGNS: ClassVar[np.ndarray] = Static[np.array([1, 1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, 1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, 1, 1, 1, -1, 1], dtype=float)]
    SCALE: ClassVar[float] = 1.0 / 4.0
    EQ_RHS: ClassVar[float] = 4 * 0.32
