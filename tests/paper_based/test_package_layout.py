"""The packages keep every public name their former single-file modules had."""

from __future__ import annotations

import importlib

import pytest

#: package -> {definition name: space-separated aliases}
PUBLIC_NAMES: dict[str, dict[str, str]] = {
    "ihaoavoa_2022": {
        "TensionCompressionSpringProblem": "TCSP",
        "WeldedBeamProblem": "WBP",
        "CantileverBeamProblem": "CBP",
        "SpeedReducerProblem": "SRP",
        "RollingElementBearingProblem": "REBP",
    },
    "moeosma_2023": {
        "SpeedReducerProblem": "SRP",
        "SpringProblem": "SP",
        "HydrostaticThrustBearingProblem": "HTBP",
        "VibratingPlatformProblem": "VPP",
        "CarSideImpactProblem": "CSP",
        "WaterResourceManagementProblem": "WRMP",
        "BulkCarriersProblem": "BCP",
        "MultiProductBatchPlantProblem": "MPBPP",
    },
    "pdo_2022": {
        "WeldedBeamProblem": "WBP",
        "PressureVesselProblem": "PVP",
        "CompressionSpringProblem": "CSP",
        "SpeedReducerProblem": "SRD",
        "ThreeBarTrussProblem": "TBTD",
        "GearTrainProblem": "GTD",
        "CantileverBeamProblem": "CBD",
        "IBeamProblem": "IBD",
        "TubularColumnProblem": "TCD",
        "PistonLeverProblem": "PLD",
        "CorrugatedBulkheadProblem": "CBHD",
        "ReinforcedConcreateBeamProblem": "RCB",
    },
    "_rwco_2020_legacy": {
        "HeatExchangerNetworkDesignCase1Problem": "p1 HENDC1P",
        "HeatExchangerNetworkDesignCase2Problem": "p2 HENDC2P",
        "HaverlyPoolingProblem": "p3 HPP",
        "BlendingPoolingSeparationProblem": "p4 BPSP",
        "PropaneIsobutaneNButaneNonsharpSeparationProblem": "p5 PINBNSP",
        "OptimalOperationAlkylationUnitProblem": "p6 OOAUP",
        "ReactorNetworkDesignProblem": "p7 RNDP",
        "ProcessSynthesis01Problem": "p8 PS01P",
        "ProcessSynthesisAndDesignProblem": "p9 PSADP",
        "ProcessFlowSheetingProblem": "p10 PFSP",
        "TwoReactorProblem": "p11 TRP",
        "ProcessSynthesis02Problem": "p12 PS02P",
        "ProcessDesignProblem": "p13 PDP",
        "MultiProductBatchPlantProblem": "p14 MPBP",
        "WeightMinimizationSpeedReducerProblem": "p15 WMSRP",
        "OptimalDesignIndustrialRefrigerationSystemProblem": "p16 ODIRSP",
        "TensionCompressionSpringDesignProblem": "p17 CCSDP",
        "PressureVesselDesignProblem": "p18 PVDP",
        "WeldedBeamDesignProblem": "p19 WBDP",
        "ThreeBarTrussDesignProblem": "p20 TBTDP",
        "MultipleDiskClutchBrakeDesignProblem": "p21 MDCBDP",
        "PlanetaryGearTrainDesignOptimizationProblem": "p22 PGTDOP",
        "StepConePulleyProblem": "p23 SCPP",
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
