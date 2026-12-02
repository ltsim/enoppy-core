"""RC45 — SOPWM for 3-Level Inverters (RWCO 2020).

Weighted harmonic distortion of a synchronous optimal PWM (SOPWM) staircase
inverter over 25 switching angles; differs from the shared base only in sign
pattern, modulation index, objective scaling and equality right-hand side.

Ported from ``cec20_func.m`` (``prob_k == 45``) of Kumar et al. (2020), Swarm
and Evolutionary Computation 56:100693.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._sopwm import _SIGNS_THREE_LEVEL, _SOPWMInverterProblem

if TYPE_CHECKING:
    import numpy as np


@define(mixins=(_SOPWMInverterProblem,), name="SOPWM for 3-Level Inverters", f_global=F_GLOBAL[45])
class SOPWMThreeLevelInverterProblem(EngineerProblem):
    """Synchronous optimal PWM for a 3-level inverter (RC45).

    Minimizes the weighted harmonic distortion of the switched waveform over
    25 switching angles in ``[0, 90]`` degrees, with the alternating sign
    pattern ``s`` of the three-level inverter, objective scale ``1`` and the
    fundamental-frequency equality ``sum(s .* cos(x*pi/180)) = 1 * m`` with
    modulation index ``m = 0.32``.
    """

    DIMS: ClassVar[int] = 25
    SIGNS: ClassVar[np.ndarray] = _SIGNS_THREE_LEVEL
    SCALE: ClassVar[float] = 1.0
    EQ_RHS: ClassVar[float] = 0.32  # 1 * m, m = 0.32
