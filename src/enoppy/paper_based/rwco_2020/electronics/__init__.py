"""Power electronics problems (RC45-RC50) from the RWCO 2020 suite."""

from __future__ import annotations

from .sopwm_eleven_level_inverter import SOPWMElevenLevelInverterProblem
from .sopwm_five_level_inverter import SOPWMFiveLevelInverterProblem
from .sopwm_nine_level_inverter import SOPWMNineLevelInverterProblem
from .sopwm_seven_level_inverter import SOPWMSevenLevelInverterProblem
from .sopwm_three_level_inverter import SOPWMThreeLevelInverterProblem
from .sopwm_tirteen_level_inverter import SOPWMTirteenLevelInverterProblem

__all__ = [
    "SOPWMElevenLevelInverterProblem",
    "SOPWMFiveLevelInverterProblem",
    "SOPWMNineLevelInverterProblem",
    "SOPWMSevenLevelInverterProblem",
    "SOPWMThreeLevelInverterProblem",
    "SOPWMTirteenLevelInverterProblem",
]
