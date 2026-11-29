#!/usr/bin/env python
# Created by "Thieu" at 08:04, 21/09/2020 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Engineering problems from the RWCO 2020 paper."""

# Paper: A Test-suite of Non-Convex Constrained Optimization Problems from the Real-World and Some Baseline Results

from ._helpers import OBJ11
from .blending_pooling_separation import BlendingPoolingSeparationProblem
from .haverly_pooling import HaverlyPoolingProblem
from .heat_exchanger_network_design_case1 import HeatExchangerNetworkDesignCase1Problem
from .heat_exchanger_network_design_case2 import HeatExchangerNetworkDesignCase2Problem
from .multi_product_batch_plant import MultiProductBatchPlantProblem
from .multiple_disk_clutch_brake_design import MultipleDiskClutchBrakeDesignProblem
from .optimal_design_industrial_refrigeration_system import OptimalDesignIndustrialRefrigerationSystemProblem
from .optimal_operation_alkylation_unit import OptimalOperationAlkylationUnitProblem
from .planetary_gear_train_design_optimization import PlanetaryGearTrainDesignOptimizationProblem
from .pressure_vessel_design import PressureVesselDesignProblem
from .process_design import ProcessDesignProblem
from .process_flow_sheeting import ProcessFlowSheetingProblem
from .process_synthesis01 import ProcessSynthesis01Problem
from .process_synthesis02 import ProcessSynthesis02Problem
from .process_synthesis_and_design import ProcessSynthesisAndDesignProblem
from .propane_isobutane_n_butane_nonsharp_separation import PropaneIsobutaneNButaneNonsharpSeparationProblem
from .reactor_network_design import ReactorNetworkDesignProblem
from .robot_gripper import RobotGripperProblem
from .step_cone_pulley import StepConePulleyProblem
from .tension_compression_spring_design import TensionCompressionSpringDesignProblem
from .three_bar_truss_design import ThreeBarTrussDesignProblem
from .two_reactor import TwoReactorProblem
from .weight_minimization_speed_reducer import WeightMinimizationSpeedReducerProblem
from .welded_beam_design import WeldedBeamDesignProblem

p1 = HENDC1P = HeatExchangerNetworkDesignCase1Problem
p2 = HENDC2P = HeatExchangerNetworkDesignCase2Problem
p3 = HPP = HaverlyPoolingProblem
p4 = BPSP = BlendingPoolingSeparationProblem
p5 = PINBNSP = PropaneIsobutaneNButaneNonsharpSeparationProblem
p6 = OOAUP = OptimalOperationAlkylationUnitProblem
p7 = RNDP = ReactorNetworkDesignProblem
p8 = PS01P = ProcessSynthesis01Problem
p9 = PSADP = ProcessSynthesisAndDesignProblem
p10 = PFSP = ProcessFlowSheetingProblem
p11 = TRP = TwoReactorProblem
p12 = PS02P = ProcessSynthesis02Problem
p13 = PDP = ProcessDesignProblem
p14 = MPBP = MultiProductBatchPlantProblem
p15 = WMSRP = WeightMinimizationSpeedReducerProblem
p16 = ODIRSP = OptimalDesignIndustrialRefrigerationSystemProblem
p17 = CCSDP = TensionCompressionSpringDesignProblem
p18 = PVDP = PressureVesselDesignProblem
p19 = WBDP = WeldedBeamDesignProblem
p20 = TBTDP = ThreeBarTrussDesignProblem
p21 = MDCBDP = MultipleDiskClutchBrakeDesignProblem
p22 = PGTDOP = PlanetaryGearTrainDesignOptimizationProblem
p23 = SCPP = StepConePulleyProblem

__all__ = [
    "HeatExchangerNetworkDesignCase1Problem",
    "HeatExchangerNetworkDesignCase2Problem",
    "HaverlyPoolingProblem",
    "BlendingPoolingSeparationProblem",
    "PropaneIsobutaneNButaneNonsharpSeparationProblem",
    "OptimalOperationAlkylationUnitProblem",
    "ReactorNetworkDesignProblem",
    "ProcessSynthesis01Problem",
    "ProcessSynthesisAndDesignProblem",
    "ProcessFlowSheetingProblem",
    "TwoReactorProblem",
    "ProcessSynthesis02Problem",
    "ProcessDesignProblem",
    "MultiProductBatchPlantProblem",
    "WeightMinimizationSpeedReducerProblem",
    "OptimalDesignIndustrialRefrigerationSystemProblem",
    "TensionCompressionSpringDesignProblem",
    "PressureVesselDesignProblem",
    "WeldedBeamDesignProblem",
    "ThreeBarTrussDesignProblem",
    "MultipleDiskClutchBrakeDesignProblem",
    "PlanetaryGearTrainDesignOptimizationProblem",
    "StepConePulleyProblem",
    "RobotGripperProblem",
    "OBJ11",
    "p1",
    "HENDC1P",
    "p2",
    "HENDC2P",
    "p3",
    "HPP",
    "p4",
    "BPSP",
    "p5",
    "PINBNSP",
    "p6",
    "OOAUP",
    "p7",
    "RNDP",
    "p8",
    "PS01P",
    "p9",
    "PSADP",
    "p10",
    "PFSP",
    "p11",
    "TRP",
    "p12",
    "PS02P",
    "p13",
    "PDP",
    "p14",
    "MPBP",
    "p15",
    "WMSRP",
    "p16",
    "ODIRSP",
    "p17",
    "CCSDP",
    "p18",
    "PVDP",
    "p19",
    "WBDP",
    "p20",
    "TBTDP",
    "p21",
    "MDCBDP",
    "p22",
    "PGTDOP",
    "p23",
    "SCPP",
]
