#!/usr/bin/env python
# Created by "Thieu" at 16:38, 05/05/2023 ----------%
#       Email: nguyenthieu2102@gmail.com            %
#       Github: https://github.com/thieu1995        %
# --------------------------------------------------%
"""Engineering problems from the MOEOSMA 2023 paper."""

# Paper: Multi-objective equilibrium optimizer slime mould algorithm and its application in solving engineering problems

from .bulk_carriers import BulkCarriersProblem
from .car_side_impact import CarSideImpactProblem
from .hydrostatic_thrust_bearing import HydrostaticThrustBearingProblem
from .multi_product_batch_plant import MultiProductBatchPlantProblem
from .speed_reducer import SpeedReducerProblem
from .spring import SpringProblem
from .vibrating_platform import VibratingPlatformProblem
from .water_resource_management import WaterResourceManagementProblem

__all__ = [
    "BulkCarriersProblem",
    "CarSideImpactProblem",
    "HydrostaticThrustBearingProblem",
    "MultiProductBatchPlantProblem",
    "SpeedReducerProblem",
    "SpringProblem",
    "VibratingPlatformProblem",
    "WaterResourceManagementProblem",
]
