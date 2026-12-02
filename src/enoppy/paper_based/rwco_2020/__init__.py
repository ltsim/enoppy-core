"""Real-world constrained optimization problems from the RWCO 2020 test suite.

Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S. (2020).
*A test-suite of non-convex constrained optimization problems from the real-world
and some baseline results.* Swarm and Evolutionary Computation, 56, 100693.
DOI: 10.1016/j.swevo.2020.100693

Each problem lives in its own module inside the package. Every problem is
available both under its descriptive class name and as ``RC01`` … ``RC57``:

Examples
--------
>>> from enoppy.paper_based.rwco_2020 import RC01, RC34, RC57
>>> problem = RC01()
>>> fitness = problem.evaluate(problem.create_solution())
"""

from ._common import F_GLOBAL, RC_META
from .chemical.blending_pooling_separation import BlendingPoolingSeparationProblem
from .chemical.haverly_pooling import HaverlyPoolingProblem
from .chemical.heat_exchanger_network_design_case1 import HeatExchangerNetworkDesignCase1Problem
from .chemical.heat_exchanger_network_design_case2 import HeatExchangerNetworkDesignCase2Problem
from .chemical.optimal_operation_alkylation_unit import OptimalOperationAlkylationUnitProblem
from .chemical.propane_isobutane_n_butane_nonsharp_separation import PropaneIsobutaneNButaneNonsharpSeparationProblem
from .chemical.reactor_network_design import ReactorNetworkDesignProblem
from .electronics.sopwm_eleven_level_inverter import SOPWMElevenLevelInverterProblem
from .electronics.sopwm_five_level_inverter import SOPWMFiveLevelInverterProblem
from .electronics.sopwm_nine_level_inverter import SOPWMNineLevelInverterProblem
from .electronics.sopwm_seven_level_inverter import SOPWMSevenLevelInverterProblem
from .electronics.sopwm_three_level_inverter import SOPWMThreeLevelInverterProblem
from .electronics.sopwm_tirteen_level_inverter import SOPWMTirteenLevelInverterProblem
from .livestock.livestock_feed_ration_beef_cattle_case1 import LivestockFeedRationBeefCattleCase1Problem
from .livestock.livestock_feed_ration_beef_cattle_case2 import LivestockFeedRationBeefCattleCase2Problem
from .livestock.livestock_feed_ration_beef_cattle_case3 import LivestockFeedRationBeefCattleCase3Problem
from .livestock.livestock_feed_ration_beef_cattle_case4 import LivestockFeedRationBeefCattleCase4Problem
from .livestock.livestock_feed_ration_dairy_cattle_case1 import LivestockFeedRationDairyCattleCase1Problem
from .livestock.livestock_feed_ration_dairy_cattle_case2 import LivestockFeedRationDairyCattleCase2Problem
from .livestock.livestock_feed_ration_dairy_cattle_case3 import LivestockFeedRationDairyCattleCase3Problem
from .mechanical.four_stage_gear_box import FourStageGearBoxProblem
from .mechanical.gas_transmission_compressor_design import GasTransmissionCompressorDesignProblem
from .mechanical.gear_train_design import GearTrainDesignProblem
from .mechanical.himmelblau_constrained import HimmelblauConstrainedProblem
from .mechanical.hydrostatic_thrust_bearing_design import HydrostaticThrustBearingDesignProblem
from .mechanical.multiple_disk_clutch_brake_design import MultipleDiskClutchBrakeDesignProblem
from .mechanical.optimal_design_industrial_refrigeration_system import OptimalDesignIndustrialRefrigerationSystemProblem
from .mechanical.planetary_gear_train_design_optimization import PlanetaryGearTrainDesignOptimizationProblem
from .mechanical.pressure_vessel_design import PressureVesselDesignProblem
from .mechanical.robot_gripper import RobotGripperProblem
from .mechanical.rolling_element_bearing import RollingElementBearingProblem
from .mechanical.step_cone_pulley import StepConePulleyProblem
from .mechanical.ten_bar_truss_design import TenBarTrussDesignProblem
from .mechanical.tension_compression_spring_case2_design import TensionCompressionSpringCase2DesignProblem
from .mechanical.tension_compression_spring_design import TensionCompressionSpringDesignProblem
from .mechanical.three_bar_truss_design import ThreeBarTrussDesignProblem
from .mechanical.topology_optimization import TopologyOptimizationProblem
from .mechanical.weight_minimization_speed_reducer import WeightMinimizationSpeedReducerProblem
from .mechanical.welded_beam_design import WeldedBeamDesignProblem
from .power.microgrid_power_flow_grid_connected import MicrogridPowerFlowGridConnectedProblem
from .power.microgrid_power_flow_islanded import MicrogridPowerFlowIslandedProblem
from .power.optimal_droop_controller_active_power_loss import OptimalDroopControllerActivePowerLossProblem
from .power.optimal_droop_controller_reactive_power_loss import OptimalDroopControllerReactivePowerLossProblem
from .power.optimal_power_flow_active_power_loss import OptimalPowerFlowActivePowerLossProblem
from .power.optimal_power_flow_fuel_cost import OptimalPowerFlowFuelCostProblem
from .power.optimal_power_flow_loss_and_fuel_cost import OptimalPowerFlowLossAndFuelCostProblem
from .power.optimal_sizing_dg_active_power_loss import OptimalSizingDGActivePowerLossProblem
from .power.optimal_sizing_dg_capacitors_reactive_power_loss import OptimalSizingDGCapacitorsReactivePowerLossProblem
from .power.optimal_sizing_single_phase_dg_phase_balancing import OptimalSizingSinglePhaseDGPhaseBalancingProblem
from .power.wind_farm_layout import WindFarmLayoutProblem
from .synthesis.multi_product_batch_plant import MultiProductBatchPlantProblem
from .synthesis.process_design import ProcessDesignProblem
from .synthesis.process_flow_sheeting import ProcessFlowSheetingProblem
from .synthesis.process_synthesis01 import ProcessSynthesis01Problem
from .synthesis.process_synthesis02 import ProcessSynthesis02Problem
from .synthesis.process_synthesis_and_design import ProcessSynthesisAndDesignProblem
from .synthesis.two_reactor import TwoReactorProblem

# --- Canonical CEC2020 names ------------------------------------------------

RC01 = HeatExchangerNetworkDesignCase1Problem
RC02 = HeatExchangerNetworkDesignCase2Problem
RC03 = OptimalOperationAlkylationUnitProblem
RC04 = ReactorNetworkDesignProblem
RC05 = HaverlyPoolingProblem
RC06 = BlendingPoolingSeparationProblem
RC07 = PropaneIsobutaneNButaneNonsharpSeparationProblem
RC08 = ProcessSynthesis01Problem
RC09 = ProcessSynthesisAndDesignProblem
RC10 = ProcessFlowSheetingProblem
RC11 = TwoReactorProblem
RC12 = ProcessSynthesis02Problem
RC13 = ProcessDesignProblem
RC14 = MultiProductBatchPlantProblem
RC15 = WeightMinimizationSpeedReducerProblem
RC16 = OptimalDesignIndustrialRefrigerationSystemProblem
RC17 = TensionCompressionSpringDesignProblem
RC18 = PressureVesselDesignProblem
RC19 = WeldedBeamDesignProblem
RC20 = ThreeBarTrussDesignProblem
RC21 = MultipleDiskClutchBrakeDesignProblem
RC22 = PlanetaryGearTrainDesignOptimizationProblem
RC23 = StepConePulleyProblem
RC24 = RobotGripperProblem
RC25 = HydrostaticThrustBearingDesignProblem
RC26 = FourStageGearBoxProblem
RC27 = TenBarTrussDesignProblem
RC28 = RollingElementBearingProblem
RC29 = GasTransmissionCompressorDesignProblem
RC30 = TensionCompressionSpringCase2DesignProblem
RC31 = GearTrainDesignProblem
RC32 = HimmelblauConstrainedProblem
RC33 = TopologyOptimizationProblem
RC34 = OptimalSizingSinglePhaseDGPhaseBalancingProblem
RC35 = OptimalSizingDGActivePowerLossProblem
RC36 = OptimalSizingDGCapacitorsReactivePowerLossProblem
RC37 = OptimalPowerFlowActivePowerLossProblem
RC38 = OptimalPowerFlowFuelCostProblem
RC39 = OptimalPowerFlowLossAndFuelCostProblem
RC40 = MicrogridPowerFlowIslandedProblem
RC41 = MicrogridPowerFlowGridConnectedProblem
RC42 = OptimalDroopControllerActivePowerLossProblem
RC43 = OptimalDroopControllerReactivePowerLossProblem
RC44 = WindFarmLayoutProblem
RC45 = SOPWMThreeLevelInverterProblem
RC46 = SOPWMFiveLevelInverterProblem
RC47 = SOPWMSevenLevelInverterProblem
RC48 = SOPWMNineLevelInverterProblem
RC49 = SOPWMElevenLevelInverterProblem
RC50 = SOPWMTirteenLevelInverterProblem
RC51 = LivestockFeedRationBeefCattleCase1Problem
RC52 = LivestockFeedRationBeefCattleCase2Problem
RC53 = LivestockFeedRationBeefCattleCase3Problem
RC54 = LivestockFeedRationBeefCattleCase4Problem
RC55 = LivestockFeedRationDairyCattleCase1Problem
RC56 = LivestockFeedRationDairyCattleCase2Problem
RC57 = LivestockFeedRationDairyCattleCase3Problem

__all__ = [
    # metadata
    "RC_META",
    "F_GLOBAL",
    # canonical names
    *[f"RC{i:02d}" for i in range(1, 58)],
    # industrial chemical processes
    "HeatExchangerNetworkDesignCase1Problem",
    "HeatExchangerNetworkDesignCase2Problem",
    "OptimalOperationAlkylationUnitProblem",
    "ReactorNetworkDesignProblem",
    "HaverlyPoolingProblem",
    "PropaneIsobutaneNButaneNonsharpSeparationProblem",
    "BlendingPoolingSeparationProblem",
    # process synthesis and design
    "ProcessSynthesis01Problem",
    "ProcessSynthesisAndDesignProblem",
    "ProcessFlowSheetingProblem",
    "TwoReactorProblem",
    "ProcessSynthesis02Problem",
    "ProcessDesignProblem",
    "MultiProductBatchPlantProblem",
    # mechanical engineering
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
    "HydrostaticThrustBearingDesignProblem",
    "FourStageGearBoxProblem",
    "TenBarTrussDesignProblem",
    "RollingElementBearingProblem",
    "GasTransmissionCompressorDesignProblem",
    "TensionCompressionSpringCase2DesignProblem",
    "GearTrainDesignProblem",
    "HimmelblauConstrainedProblem",
    "TopologyOptimizationProblem",
    # power systems
    "OptimalSizingSinglePhaseDGPhaseBalancingProblem",
    "OptimalSizingDGActivePowerLossProblem",
    "OptimalSizingDGCapacitorsReactivePowerLossProblem",
    "OptimalPowerFlowActivePowerLossProblem",
    "OptimalPowerFlowFuelCostProblem",
    "OptimalPowerFlowLossAndFuelCostProblem",
    "MicrogridPowerFlowIslandedProblem",
    "MicrogridPowerFlowGridConnectedProblem",
    "OptimalDroopControllerActivePowerLossProblem",
    "OptimalDroopControllerReactivePowerLossProblem",
    "WindFarmLayoutProblem",
    # power electronics
    "SOPWMThreeLevelInverterProblem",
    "SOPWMFiveLevelInverterProblem",
    "SOPWMSevenLevelInverterProblem",
    "SOPWMNineLevelInverterProblem",
    "SOPWMElevenLevelInverterProblem",
    "SOPWMTirteenLevelInverterProblem",
    # livestock feed ration
    "LivestockFeedRationBeefCattleCase1Problem",
    "LivestockFeedRationBeefCattleCase2Problem",
    "LivestockFeedRationBeefCattleCase3Problem",
    "LivestockFeedRationBeefCattleCase4Problem",
    "LivestockFeedRationDairyCattleCase1Problem",
    "LivestockFeedRationDairyCattleCase2Problem",
    "LivestockFeedRationDairyCattleCase3Problem",
]
