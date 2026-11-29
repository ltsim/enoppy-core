"""Pytest configuration for the enoppy test suite."""

from __future__ import annotations

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register the baseline refresh flag."""
    parser.addoption(
        "--update-baseline",
        action="store_true",
        default=False,
        help="Rewrite the baseline CSVs under tests/fixtures/ from the current models before running.",
    )


@pytest.fixture(scope="session", autouse=True)
def _refresh_baseline(request: pytest.FixtureRequest) -> None:
    """Rewrite every baseline CSV when ``--update-baseline`` is passed.

    Doing it once, before collection runs the assertions, keeps regeneration
    independent of test ordering and also works on a checkout where the data
    directory is missing.
    """
    if not request.config.getoption("--update-baseline"):
        return
    from tests.paper_based._baseline import capture, write
    from tests.paper_based._paper_baseline import ALL_PROBLEMS
    from tests.paper_based._paper_baseline import write as write_paper
    from tests.paper_based._rwco_support import ALL_RC

    for rc in ALL_RC:
        write(capture(rc))
    for key in ALL_PROBLEMS:
        write_paper(key)
