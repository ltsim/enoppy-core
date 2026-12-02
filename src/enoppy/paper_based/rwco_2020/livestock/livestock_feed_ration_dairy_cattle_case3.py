"""RC57 — Livestock Feed Ration - Dairy Cattle (case 3) (RWCO 2020).

Minimizes the ration cost ``x . P[0]`` over 64 feed ingredients subject to six
nutrient equalities from the official ``FunctionRM_dairy.csv`` table, with the
single all-zero inequality the MATLAB evaluator returns.

Ported from ``cec20_func.m`` (``prob_k == 57``) of Kumar et al. (2020),
*A test-suite of non-convex constrained optimization problems from the
real-world and some baseline results*, Swarm and Evolutionary Computation
56:100693.
"""

from __future__ import annotations

from typing import ClassVar

from enoppy.engineer import EngineerProblem
from enoppy.functions import define
from enoppy.paper_based.rwco_2020._common import F_GLOBAL

from ._livestock import _LivestockFeedRationProblem


@define(mixins=(_LivestockFeedRationProblem,), name="Livestock Feed Ration - Dairy Cattle (case 3)", f_global=F_GLOBAL[57])
class LivestockFeedRationDairyCattleCase3Problem(EngineerProblem):
    """Livestock feed ration optimization for dairy cattle, case 3 (RC57).

    Minimizes the cost of a 64-ingredient ration over the box ``(0, 10)^64``
    subject to the six case-3 equalities (dry-matter intake, four nutrient
    fractions and the blended-ingredient sum) plus the single all-zero
    inequality the MATLAB evaluator returns.
    """

    DIMS: ClassVar[int] = 64
    RC: ClassVar[int] = 57
    BEEF: ClassVar[bool] = False
