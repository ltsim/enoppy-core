#!/usr/bin/env python
# Created by "Thieu" at 15:00, 29/07/2022 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Engineering problems from the PDO 2022 paper."""

# Paper: Prairie Dog Optimization Algorithm (PDO-2022)

from .cantilever_beam import CantileverBeamProblem
from .compression_spring import CompressionSpringProblem
from .corrugated_bulkhead import CorrugatedBulkheadProblem
from .gear_train import GearTrainProblem
from .i_beam import IBeamProblem
from .piston_lever import PistonLeverProblem
from .pressure_vessel import PressureVesselProblem
from .reinforced_concreate_beam import ReinforcedConcreateBeamProblem
from .speed_reducer import SpeedReducerProblem
from .three_bar_truss import ThreeBarTrussProblem
from .tubular_column import TubularColumnProblem
from .welded_beam import WeldedBeamProblem

WBP = WeldedBeamProblem
PVP = PressureVesselProblem
CSP = CompressionSpringProblem
SRD = SpeedReducerProblem
TBTD = ThreeBarTrussProblem
GTD = GearTrainProblem
CBD = CantileverBeamProblem
IBD = IBeamProblem
TCD = TubularColumnProblem
PLD = PistonLeverProblem
CBHD = CorrugatedBulkheadProblem
RCB = ReinforcedConcreateBeamProblem

__all__ = [
    "WeldedBeamProblem",
    "PressureVesselProblem",
    "CompressionSpringProblem",
    "SpeedReducerProblem",
    "ThreeBarTrussProblem",
    "GearTrainProblem",
    "CantileverBeamProblem",
    "IBeamProblem",
    "TubularColumnProblem",
    "PistonLeverProblem",
    "CorrugatedBulkheadProblem",
    "ReinforcedConcreateBeamProblem",
    "WBP",
    "PVP",
    "CSP",
    "SRD",
    "TBTD",
    "GTD",
    "CBD",
    "IBD",
    "TCD",
    "PLD",
    "CBHD",
    "RCB",
]
