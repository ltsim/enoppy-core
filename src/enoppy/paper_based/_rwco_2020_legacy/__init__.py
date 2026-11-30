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
    "BPSP",
    "CCSDP",
    "HENDC1P",
    "HENDC2P",
    "HPP",
    "MDCBDP",
    "MPBP",
    "OBJ11",
    "ODIRSP",
    "OOAUP",
    "PDP",
    "PFSP",
    "PGTDOP",
    "PINBNSP",
    "PS01P",
    "PS02P",
    "PSADP",
    "PVDP",
    "RNDP",
    "SCPP",
    "TBTDP",
    "TRP",
    "WBDP",
    "WMSRP",
    "BlendingPoolingSeparationProblem",
    "HaverlyPoolingProblem",
    "HeatExchangerNetworkDesignCase1Problem",
    "HeatExchangerNetworkDesignCase2Problem",
    "MultiProductBatchPlantProblem",
    "MultipleDiskClutchBrakeDesignProblem",
    "OptimalDesignIndustrialRefrigerationSystemProblem",
    "OptimalOperationAlkylationUnitProblem",
    "PlanetaryGearTrainDesignOptimizationProblem",
    "PressureVesselDesignProblem",
    "ProcessDesignProblem",
    "ProcessFlowSheetingProblem",
    "ProcessSynthesis01Problem",
    "ProcessSynthesis02Problem",
    "ProcessSynthesisAndDesignProblem",
    "PropaneIsobutaneNButaneNonsharpSeparationProblem",
    "ReactorNetworkDesignProblem",
    "RobotGripperProblem",
    "StepConePulleyProblem",
    "TensionCompressionSpringDesignProblem",
    "ThreeBarTrussDesignProblem",
    "TwoReactorProblem",
    "WeightMinimizationSpeedReducerProblem",
    "WeldedBeamDesignProblem",
    "p1",
    "p2",
    "p3",
    "p4",
    "p5",
    "p6",
    "p7",
    "p8",
    "p9",
    "p10",
    "p11",
    "p12",
    "p13",
    "p14",
    "p15",
    "p16",
    "p17",
    "p18",
    "p19",
    "p20",
    "p21",
    "p22",
    "p23",
]
