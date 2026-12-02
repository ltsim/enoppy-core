"""Sphinx configuration for enoppy-core."""

from __future__ import annotations

import importlib
import inspect
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import enoppy  # noqa: E402

project = "enoppy-core"
author = "Thieu, LTSIM"
copyright = "2026, Thieu & LTSIM (GPLv3)"
version = enoppy.__VERSION__
release = enoppy.__VERSION__

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.intersphinx",
    "sphinx.ext.linkcode",
    "sphinx.ext.napoleon",
    "myst_parser",
    "sphinxcontrib.bibtex",
]

exclude_patterns = ["_build", "build", "Thumbs.db", ".DS_Store"]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "dollarmath",
    "amsmath",
]
myst_heading_anchors = 3

bibtex_bibfiles = ["../references.bib"]
bibtex_default_style = "unsrt"

napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_use_ivar = True

add_module_names = False
python_use_unqualified_type_names = True

autodoc_member_order = "alphabetical"
autodoc_default_options = {
    "members": True,
    "show-inheritance": True,
}
autosummary_generate = True

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
    "scipy": ("https://docs.scipy.org/doc/scipy/", None),
}

GITHUB_REPO_URL = "https://github.com/ltsim/enoppy-core/blob/main"


def linkcode_resolve(domain: str, info: dict[str, str]) -> str | None:
    """Resolve Python objects to their GitHub source URL with line numbers."""
    if domain != "py" or not info.get("module"):
        return None

    mod = importlib.import_module(info["module"])
    obj: object = mod
    for part in info["fullname"].split("."):
        obj = getattr(obj, part, None)
        if obj is None:
            return None

    obj = inspect.unwrap(obj)  # type: ignore[arg-type]
    try:
        source_file = inspect.getsourcefile(obj)  # type: ignore[arg-type]
        lines, start_line = inspect.getsourcelines(obj)  # type: ignore[arg-type]
    except (OSError, TypeError):
        return None

    if source_file is None:
        return None

    try:
        rel_path = Path(source_file).resolve().relative_to(ROOT)
    except ValueError:
        return None

    end_line = start_line + len(lines) - 1
    return f"{GITHUB_REPO_URL}/{rel_path.as_posix()}#L{start_line}-L{end_line}"


html_theme = "alabaster"
html_title = f"{project} {release}"
html_favicon = "assets/logo.svg"
