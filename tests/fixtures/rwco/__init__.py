"""Golden-value fixtures for the RWCO 2020 (CEC2020) suite.

Two independent sources, both committed so the tests are hermetic:

* ``legacy_baseline.json`` — objective / constraint values produced by the
  pre-refactor module (``enoppy.paper_based._rwco_2020_legacy`` on branch
  ``development/problems`` at the moment of the split) for RC01-RC24 at fixed
  solution vectors. These pin the behaviour that was already shipped; a test
  failure here means the refactor changed an existing answer.
* ``official_reference.json`` — best-known objective values ``f(x*)`` from
  Table 4 of Kumar et al. (2020), DOI 10.1016/j.swevo.2020.100693, plus the
  official dimension / constraint counts.

Regenerate the legacy file with::

    uv run python scripts/regenerate_rwco_legacy_golden.py
"""

from __future__ import annotations

import json
from pathlib import Path

_HERE = Path(__file__).parent

with (_HERE / "legacy_baseline.json").open(encoding="utf-8") as _fh:
    LEGACY_BASELINE: dict = json.load(_fh)

with (_HERE / "official_reference.json").open(encoding="utf-8") as _fh:
    OFFICIAL_REFERENCE: dict = json.load(_fh)

__all__ = ["LEGACY_BASELINE", "OFFICIAL_REFERENCE"]
