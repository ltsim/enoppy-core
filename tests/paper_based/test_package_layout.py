"""Each package exports every public name its former single-file module had."""

from __future__ import annotations

import importlib

import pytest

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


@pytest.mark.parametrize("package", PUBLIC_NAMES)
def test_public_names_and_aliases(package: str) -> None:
    """Each definition imports from its package and each alias is the same object."""
    module = importlib.import_module(f"enoppy.paper_based.{package}")
    for name, aliases in PUBLIC_NAMES[package].items():
        obj = getattr(module, name)
        for alias in aliases.split():
            assert getattr(module, alias) is obj
        assert {name, *aliases.split()} <= set(module.__all__)
