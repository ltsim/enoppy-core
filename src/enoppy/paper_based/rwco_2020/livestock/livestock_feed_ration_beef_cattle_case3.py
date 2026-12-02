"""RC53 — Livestock Feed Ration - Beef Cattle (case 3) (RWCO 2020).

Minimizes the ration cost ``x . P[0]`` over 59 feed ingredients subject to 14
nutrient-range inequalities plus one net-energy equality, taken from the
official ``FunctionRM_feed.csv`` table.

Ported from ``cec20_func.m`` (``prob_k == 53``) of Kumar et al. (2020),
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


@define(mixins=(_LivestockFeedRationProblem,), name="Livestock Feed Ration - Beef Cattle (case 3)", f_global=F_GLOBAL[53])
class LivestockFeedRationBeefCattleCase3Problem(EngineerProblem):
    """Livestock feed ration optimization for beef cattle, case 3 (RC53).

    Minimizes the cost of a 59-ingredient ration over the box ``(0, 10)^59``
    subject to the 14 shared nutrient-range inequalities (total digestible
    nutrients, calcium, phosphorus, dry matter, forage fraction, digestible
    energy and grain amount) and the single net-energy-for-maintenance
    equality with the case-3 right-hand side ``8.7``.
    """

    DIMS: ClassVar[int] = 59
    RC: ClassVar[int] = 53
    BEEF: ClassVar[bool] = True
