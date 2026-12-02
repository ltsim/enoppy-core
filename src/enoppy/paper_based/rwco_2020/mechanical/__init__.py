"""Mechanical engineering problems (RC15-RC33) from the RWCO 2020 suite."""

from __future__ import annotations

from .four_stage_gear_box import FourStageGearBoxProblem
from .gas_transmission_compressor_design import GasTransmissionCompressorDesignProblem
from .gear_train_design import GearTrainDesignProblem
from .himmelblau_constrained import HimmelblauConstrainedProblem
from .hydrostatic_thrust_bearing_design import HydrostaticThrustBearingDesignProblem
from .multiple_disk_clutch_brake_design import MultipleDiskClutchBrakeDesignProblem
from .optimal_design_industrial_refrigeration_system import OptimalDesignIndustrialRefrigerationSystemProblem
from .planetary_gear_train_design_optimization import PlanetaryGearTrainDesignOptimizationProblem
from .pressure_vessel_design import PressureVesselDesignProblem
from .robot_gripper import RobotGripperProblem
from .rolling_element_bearing import RollingElementBearingProblem
from .step_cone_pulley import StepConePulleyProblem
from .ten_bar_truss_design import TenBarTrussDesignProblem
from .tension_compression_spring_case2_design import TensionCompressionSpringCase2DesignProblem
from .tension_compression_spring_design import TensionCompressionSpringDesignProblem
from .three_bar_truss_design import ThreeBarTrussDesignProblem
from .topology_optimization import TopologyOptimizationProblem
from .weight_minimization_speed_reducer import WeightMinimizationSpeedReducerProblem
from .welded_beam_design import WeldedBeamDesignProblem

__all__ = [
    "FourStageGearBoxProblem",
    "GasTransmissionCompressorDesignProblem",
    "GearTrainDesignProblem",
    "HimmelblauConstrainedProblem",
    "HydrostaticThrustBearingDesignProblem",
    "MultipleDiskClutchBrakeDesignProblem",
    "OptimalDesignIndustrialRefrigerationSystemProblem",
    "PlanetaryGearTrainDesignOptimizationProblem",
    "PressureVesselDesignProblem",
    "RobotGripperProblem",
    "RollingElementBearingProblem",
    "StepConePulleyProblem",
    "TenBarTrussDesignProblem",
    "TensionCompressionSpringCase2DesignProblem",
    "TensionCompressionSpringDesignProblem",
    "ThreeBarTrussDesignProblem",
    "TopologyOptimizationProblem",
    "WeightMinimizationSpeedReducerProblem",
    "WeldedBeamDesignProblem",
]
