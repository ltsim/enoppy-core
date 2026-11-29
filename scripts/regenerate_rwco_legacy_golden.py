"""Regenerate the RWCO 2020 legacy golden fixture.

Captures objective / constraint values from the pre-refactor module
(``enoppy.paper_based._rwco_2020_legacy``) for RC01-RC24 at fixed solution
vectors, so later refactors can prove they did not change shipped behaviour.

Run from the repository root::

    uv run python scripts/regenerate_rwco_legacy_golden.py
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from enoppy.paper_based import _rwco_2020_legacy as legacy

RC_TO_CLASS = {
    1: "HeatExchangerNetworkDesignCase1Problem",
    2: "HeatExchangerNetworkDesignCase2Problem",
    3: "OptimalOperationAlkylationUnitProblem",
    4: "ReactorNetworkDesignProblem",
    5: "HaverlyPoolingProblem",
    6: "PropaneIsobutaneNButaneNonsharpSeparationProblem",
    7: "BlendingPoolingSeparationProblem",
    8: "ProcessSynthesis01Problem",
    9: "ProcessSynthesisAndDesignProblem",
    10: "ProcessFlowSheetingProblem",
    11: "TwoReactorProblem",
    12: "ProcessSynthesis02Problem",
    13: "ProcessDesignProblem",
    14: "MultiProductBatchPlantProblem",
    15: "WeightMinimizationSpeedReducerProblem",
    16: "OptimalDesignIndustrialRefrigerationSystemProblem",
    17: "TensionCompressionSpringDesignProblem",
    18: "PressureVesselDesignProblem",
    19: "WeldedBeamDesignProblem",
    20: "ThreeBarTrussDesignProblem",
    21: "MultipleDiskClutchBrakeDesignProblem",
    22: "PlanetaryGearTrainDesignOptimizationProblem",
    23: "StepConePulleyProblem",
    24: "RobotGripperProblem",
}

SEEDS = (1, 42, 2026)
OUT = Path("tests/fixtures/rwco/legacy_baseline.json")


def main() -> None:
    """Write the legacy baseline JSON."""
    payload: dict[str, dict] = {}
    for rc, cls in RC_TO_CLASS.items():
        old = getattr(legacy, cls)
        samples = []
        error = None
        for seed in SEEDS:
            try:
                prob = old()
                rng = np.random.default_rng(seed)
                x = np.asarray(rng.uniform(prob.lb, prob.ub), dtype=float)
                if prob.amend_position is not legacy.Engineer.amend_position:
                    x = np.asarray(prob.amend_position(x.copy(), prob.lb, prob.ub), dtype=float)
                objs = np.asarray(prob.get_objs(x), dtype=float).ravel()
                cons = np.asarray(prob.get_cons(x), dtype=float).ravel()
                samples.append(
                    {
                        "seed": seed,
                        "x": [float(v) for v in x],
                        "objs": [float(v) for v in objs],
                        "cons": [float(v) for v in cons],
                    }
                )
            except Exception as exc:  # the legacy module crashed on several problems
                error = f"{type(exc).__name__}: {exc}"
                break
        entry: dict = {"class": cls, "samples": samples}
        if error:
            entry["unavailable"] = True
            entry["error"] = error
        payload[f"RC{rc:02d}"] = entry
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=1, sort_keys=True), encoding="utf-8")
    usable = sum(1 for v in payload.values() if v["samples"])
    print(f"wrote {OUT} ({usable}/{len(RC_TO_CLASS)} problems with golden values)")  # noqa: T201


if __name__ == "__main__":
    main()
