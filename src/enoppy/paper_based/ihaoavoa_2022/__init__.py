#!/usr/bin/env python
# Created by "Thieu" at 16:25, 09/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Engineering problems from the IHAOAVOA 2022 paper."""

# Paper: IHAOAVOA: An improved hybrid aquila optimizer and African vultures optimization algorithm for global optimization problems

from .cantilever_beam import CantileverBeamProblem
from .rolling_element_bearing import RollingElementBearingProblem
from .speed_reducer import SpeedReducerProblem
from .tension_compression_spring import TensionCompressionSpringProblem
from .welded_beam import WeldedBeamProblem

TCSP = TensionCompressionSpringProblem
WBP = WeldedBeamProblem
CBP = CantileverBeamProblem
SRP = SpeedReducerProblem
REBP = RollingElementBearingProblem

__all__ = [
    "CBP",
    "REBP",
    "SRP",
    "TCSP",
    "WBP",
    "CantileverBeamProblem",
    "RollingElementBearingProblem",
    "SpeedReducerProblem",
    "TensionCompressionSpringProblem",
    "WeldedBeamProblem",
]
