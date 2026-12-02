"""Each package exports every public name its former single-file module had."""

from __future__ import annotations

import importlib
import re

import pytest

from enoppy.engineer import EngineerBase, EngineerProblem

#: package -> exported definitions
PUBLIC_NAMES: dict[str, dict[str, str]] = {
    "ihaoavoa_2022": {
        "TensionCompressionSpringProblem": "",
        "WeldedBeamProblem": "",
        "CantileverBeamProblem": "",
        "SpeedReducerProblem": "",
        "RollingElementBearingProblem": "",
    },
    "moeosma_2023": {
        "SpeedReducerProblem": "",
        "SpringProblem": "",
        "HydrostaticThrustBearingProblem": "",
        "VibratingPlatformProblem": "",
        "CarSideImpactProblem": "",
        "WaterResourceManagementProblem": "",
        "BulkCarriersProblem": "",
        "MultiProductBatchPlantProblem": "",
    },
    "pdo_2022": {
        "WeldedBeamProblem": "",
        "PressureVesselProblem": "",
        "CompressionSpringProblem": "",
        "SpeedReducerProblem": "",
        "ThreeBarTrussProblem": "",
        "GearTrainProblem": "",
        "CantileverBeamProblem": "",
        "IBeamProblem": "",
        "TubularColumnProblem": "",
        "PistonLeverProblem": "",
        "CorrugatedBulkheadProblem": "",
        "ReinforcedConcreateBeamProblem": "",
    },
    "rwco_2020": {
        "HeatExchangerNetworkDesignCase1Problem": "RC01",
        "HeatExchangerNetworkDesignCase2Problem": "RC02",
        "OptimalOperationAlkylationUnitProblem": "RC03",
        "ReactorNetworkDesignProblem": "RC04",
        "HaverlyPoolingProblem": "RC05",
        "BlendingPoolingSeparationProblem": "RC06",
        "PropaneIsobutaneNButaneNonsharpSeparationProblem": "RC07",
        "ProcessSynthesis01Problem": "RC08",
        "ProcessSynthesisAndDesignProblem": "RC09",
        "ProcessFlowSheetingProblem": "RC10",
        "TwoReactorProblem": "RC11",
        "ProcessSynthesis02Problem": "RC12",
        "ProcessDesignProblem": "RC13",
        "MultiProductBatchPlantProblem": "RC14",
        "WeightMinimizationSpeedReducerProblem": "RC15",
        "OptimalDesignIndustrialRefrigerationSystemProblem": "RC16",
        "TensionCompressionSpringDesignProblem": "RC17",
        "PressureVesselDesignProblem": "RC18",
        "WeldedBeamDesignProblem": "RC19",
        "ThreeBarTrussDesignProblem": "RC20",
        "MultipleDiskClutchBrakeDesignProblem": "RC21",
        "PlanetaryGearTrainDesignOptimizationProblem": "RC22",
        "StepConePulleyProblem": "RC23",
        "RobotGripperProblem": "RC24",
        "HydrostaticThrustBearingDesignProblem": "RC25",
        "FourStageGearBoxProblem": "RC26",
        "TenBarTrussDesignProblem": "RC27",
        "RollingElementBearingProblem": "RC28",
        "GasTransmissionCompressorDesignProblem": "RC29",
        "TensionCompressionSpringCase2DesignProblem": "RC30",
        "GearTrainDesignProblem": "RC31",
        "HimmelblauConstrainedProblem": "RC32",
        "TopologyOptimizationProblem": "RC33",
        "OptimalSizingSinglePhaseDGPhaseBalancingProblem": "RC34",
        "OptimalSizingDGActivePowerLossProblem": "RC35",
        "OptimalSizingDGCapacitorsReactivePowerLossProblem": "RC36",
        "OptimalPowerFlowActivePowerLossProblem": "RC37",
        "OptimalPowerFlowFuelCostProblem": "RC38",
        "OptimalPowerFlowLossAndFuelCostProblem": "RC39",
        "MicrogridPowerFlowIslandedProblem": "RC40",
        "MicrogridPowerFlowGridConnectedProblem": "RC41",
        "OptimalDroopControllerActivePowerLossProblem": "RC42",
        "OptimalDroopControllerReactivePowerLossProblem": "RC43",
        "WindFarmLayoutProblem": "RC44",
        "SOPWMThreeLevelInverterProblem": "RC45",
        "SOPWMFiveLevelInverterProblem": "RC46",
        "SOPWMSevenLevelInverterProblem": "RC47",
        "SOPWMNineLevelInverterProblem": "RC48",
        "SOPWMElevenLevelInverterProblem": "RC49",
        "SOPWMTirteenLevelInverterProblem": "RC50",
        "LivestockFeedRationBeefCattleCase1Problem": "RC51",
        "LivestockFeedRationBeefCattleCase2Problem": "RC52",
        "LivestockFeedRationBeefCattleCase3Problem": "RC53",
        "LivestockFeedRationBeefCattleCase4Problem": "RC54",
        "LivestockFeedRationDairyCattleCase1Problem": "RC55",
        "LivestockFeedRationDairyCattleCase2Problem": "RC56",
        "LivestockFeedRationDairyCattleCase3Problem": "RC57",
    },
    "_rwco_2020_legacy": {
        "HeatExchangerNetworkDesignCase1Problem": "",
        "HeatExchangerNetworkDesignCase2Problem": "",
        "HaverlyPoolingProblem": "",
        "BlendingPoolingSeparationProblem": "",
        "PropaneIsobutaneNButaneNonsharpSeparationProblem": "",
        "OptimalOperationAlkylationUnitProblem": "",
        "ReactorNetworkDesignProblem": "",
        "ProcessSynthesis01Problem": "",
        "ProcessSynthesisAndDesignProblem": "",
        "ProcessFlowSheetingProblem": "",
        "TwoReactorProblem": "",
        "ProcessSynthesis02Problem": "",
        "ProcessDesignProblem": "",
        "MultiProductBatchPlantProblem": "",
        "WeightMinimizationSpeedReducerProblem": "",
        "OptimalDesignIndustrialRefrigerationSystemProblem": "",
        "TensionCompressionSpringDesignProblem": "",
        "PressureVesselDesignProblem": "",
        "WeldedBeamDesignProblem": "",
        "ThreeBarTrussDesignProblem": "",
        "MultipleDiskClutchBrakeDesignProblem": "",
        "PlanetaryGearTrainDesignOptimizationProblem": "",
        "StepConePulleyProblem": "",
        "RobotGripperProblem": "",
        "OBJ11": "",
    },
}


def _module_stem(class_name: str) -> str:
    """Return the snake_case module name a problem class must live in."""
    stem = class_name.removesuffix("Problem")
    stem = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", stem)
    stem = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", stem)
    return stem.lower()


#: rwco_2020 area subpackage -> the RC numbers it contains
RWCO_AREAS: dict[str, range] = {
    "chemical": range(1, 8),
    "synthesis": range(8, 15),
    "mechanical": range(15, 34),
    "power": range(34, 45),
    "electronics": range(45, 51),
    "livestock": range(51, 58),
}


def _rwco_area(alias: str) -> str:
    """Return the area subpackage for an RC alias such as ``RC34``."""
    rc = int(alias[2:])
    return next(area for area, numbers in RWCO_AREAS.items() if rc in numbers)


@pytest.mark.parametrize("package", PUBLIC_NAMES)
def test_public_names_and_aliases(package: str) -> None:
    """Each definition imports from its package and each alias is the same object."""
    module = importlib.import_module(f"enoppy.paper_based.{package}")
    for name, aliases in PUBLIC_NAMES[package].items():
        obj = getattr(module, name)
        for alias in aliases.split():
            assert getattr(module, alias) is obj
        assert {name, *aliases.split()} <= set(module.__all__)


@pytest.mark.parametrize("package", PUBLIC_NAMES)
def test_one_class_per_module(package: str) -> None:
    """Every exported problem lives in its own snake_case module."""
    module = importlib.import_module(f"enoppy.paper_based.{package}")
    for name, aliases in PUBLIC_NAMES[package].items():
        obj = getattr(module, name)
        if not isinstance(obj, type):
            continue  # OBJ11 is a helper function, not a problem class.
        expected = f"{module.__name__}.{_module_stem(name)}"
        if package == "rwco_2020":
            expected = f"{module.__name__}.{_rwco_area(aliases)}.{_module_stem(name)}"
        assert obj.__module__ == expected, f"{name} is defined in {obj.__module__}, expected {expected}"
        defining = importlib.import_module(obj.__module__)
        public = [member for member, value in vars(defining).items() if isinstance(value, type) and not member.startswith("_") and value.__module__ == defining.__name__]
        assert public == [name], f"{obj.__module__} defines {public}, expected only {name}"


@pytest.mark.parametrize("package", [name for name in PUBLIC_NAMES if name != "_rwco_2020_legacy"])
def test_problems_are_engineer_problems(package: str) -> None:
    """Each public problem is an EngineerProblem and never lists Engineer as a base.

    The frozen ``_rwco_2020_legacy`` copy is excluded: it is the documented
    pre-refactor exception that still derives from ``Engineer`` directly.
    """
    module = importlib.import_module(f"enoppy.paper_based.{package}")
    offenders = []
    for name in PUBLIC_NAMES[package]:
        obj = getattr(module, name)
        if not isinstance(obj, type):
            continue  # OBJ11 is a helper function, not a problem class.
        if not issubclass(obj, EngineerProblem):
            offenders.append(f"{package}.{name}: {obj.__name__} is not an EngineerProblem")
        if not issubclass(obj, EngineerBase):
            offenders.append(f"{package}.{name}: {obj.__name__} is not an Engineer")
        if EngineerBase in obj.__bases__:
            offenders.append(f"{package}.{name}: {obj.__name__} lists Engineer as a direct base")
    assert not offenders, "\n".join(offenders)


@pytest.mark.parametrize("area", RWCO_AREAS)
def test_rwco_area_packages_export_their_classes(area: str) -> None:
    """Each area subpackage re-exports exactly the classes of its RC range."""
    module = importlib.import_module(f"enoppy.paper_based.rwco_2020.{area}")
    package = importlib.import_module("enoppy.paper_based.rwco_2020")
    expected = {name for name, alias in PUBLIC_NAMES["rwco_2020"].items() if _rwco_area(alias) == area}
    assert set(module.__all__) == expected
    for name in expected:
        assert getattr(module, name) is getattr(package, name)
