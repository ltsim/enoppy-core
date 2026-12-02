"""RC49 — SOPWM for 11-Level Inverters (RWCO 2020).

Weighted harmonic distortion of a synchronous optimal PWM (SOPWM) staircase
inverter over 30 switching angles; differs from the shared base only in sign
pattern, modulation index, objective scaling and equality right-hand side.

Ported from ``cec20_func.m`` (``prob_k == 49``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693.
"""

from __future__ import annotations

from typing import ClassVar

import numpy as np

from enoppy.engineer import EngineerProblem
from enoppy.functions import Static, define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._sopwm import _SOPWMInverterProblem


@define(mixins=(_SOPWMInverterProblem,), name="SOPWM for 11-Level Inverters", f_global=F_GLOBAL[49])
class SOPWMElevenLevelInverterProblem(EngineerProblem):
    """Synchronous optimal PWM for an 11-level inverter (RC49).

    Minimizes the weighted harmonic distortion of the switched waveform over
    30 switching angles in ``[0, 90]`` degrees, with the eleven-level sign
    pattern ``s``, objective scale ``1/5`` and the fundamental-frequency
    equality ``sum(s .* cos(x*pi/180)) = 5 * m`` with ``m = 0.3333``.
    """

    DIMS: ClassVar[int] = 30
    SIGNS: ClassVar[np.ndarray] = Static[np.array([1, -1, 1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 1, -1, -1, -1, 1, 1, 1, 1, -1, 1, 1, -1, -1, 1, -1, -1], dtype=float)]
    SCALE: ClassVar[float] = 1.0 / 5.0
    EQ_RHS: ClassVar[float] = 5 * 0.3333
