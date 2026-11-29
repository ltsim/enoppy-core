"""Real-world constrained optimization problems from the RWCO 2020 test suite.

Kumar, A., Wu, G., Ali, M. Z., Mallipeddi, R., Suganthan, P. N., & Das, S. (2020).
*A test-suite of non-convex constrained optimization problems from the real-world
and some baseline results.* Swarm and Evolutionary Computation, 56, 100693.
DOI: 10.1016/j.swevo.2020.100693

The 57 problems are grouped by engineering area. Every problem is available both
under its descriptive class name and as ``RC01`` … ``RC57``:

Examples
--------
>>> from enoppy.paper_based.rwco_2020 import RC01, RC34, RC57
>>> problem = RC01()
>>> fitness = problem.evaluate(problem.create_solution())
"""

from ._common import F_GLOBAL, RC_META
from .chemical import (
    BlendingPoolingSeparationProblem,
    HaverlyPoolingProblem,
    HeatExchangerNetworkDesignCase1Problem,
    HeatExchangerNetworkDesignCase2Problem,
    OptimalOperationAlkylationUnitProblem,
    PropaneIsobutaneNButaneNonsharpSeparationProblem,
    ReactorNetworkDesignProblem,
)
from .electronics import (
    SOPWMElevenLevelInverterProblem,
    SOPWMFiveLevelInverterProblem,
    SOPWMNineLevelInverterProblem,
    SOPWMSevenLevelInverterProblem,
    SOPWMThreeLevelInverterProblem,
    SOPWMTirteenLevelInverterProblem,
)
from .livestock import (
    LivestockFeedRationBeefCattleCase1Problem,
    LivestockFeedRationBeefCattleCase2Problem,
    LivestockFeedRationBeefCattleCase3Problem,
    LivestockFeedRationBeefCattleCase4Problem,
    LivestockFeedRationDairyCattleCase1Problem,
    LivestockFeedRationDairyCattleCase2Problem,
    LivestockFeedRationDairyCattleCase3Problem,
)
from .mechanical import (
    FourStageGearBoxProblem,
    GasTransmissionCompressorDesignProblem,
    GearTrainDesignProblem,
    HimmelblauConstrainedProblem,
    HydrostaticThrustBearingDesignProblem,
    MultipleDiskClutchBrakeDesignProblem,
    OptimalDesignIndustrialRefrigerationSystemProblem,
    PlanetaryGearTrainDesignOptimizationProblem,
    PressureVesselDesignProblem,
    RobotGripperProblem,
    RollingElementBearingProblem,
    StepConePulleyProblem,
    TenBarTrussDesignProblem,
    TensionCompressionSpringCase2DesignProblem,
    TensionCompressionSpringDesignProblem,
    ThreeBarTrussDesignProblem,
    TopologyOptimizationProblem,
    WeightMinimizationSpeedReducerProblem,
    WeldedBeamDesignProblem,
)
from .power import (
    MicrogridPowerFlowGridConnectedProblem,
    MicrogridPowerFlowIslandedProblem,
    OptimalDroopControllerActivePowerLossProblem,
    OptimalDroopControllerReactivePowerLossProblem,
    OptimalPowerFlowActivePowerLossProblem,
    OptimalPowerFlowFuelCostProblem,
    OptimalPowerFlowLossAndFuelCostProblem,
    OptimalSizingDGActivePowerLossProblem,
    OptimalSizingDGCapacitorsReactivePowerLossProblem,
    OptimalSizingSinglePhaseDGPhaseBalancingProblem,
    WindFarmLayoutProblem,
)
from .synthesis import (
    MultiProductBatchPlantProblem,
    ProcessDesignProblem,
    ProcessFlowSheetingProblem,
    ProcessSynthesis01Problem,
    ProcessSynthesis02Problem,
    ProcessSynthesisAndDesignProblem,
    TwoReactorProblem,
)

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
