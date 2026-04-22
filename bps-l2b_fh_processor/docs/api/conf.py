# SPDX-License-Identifier: MIT
# Sphinx configuration for bps-l2b_fh_processor API documentation.
import sys
from pathlib import Path

# Ensure the src/ layout is on the path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

# Project information
project = "BPS L2b FH Processor"
author = "ARESYS S.r.l. / ESA"
copyright = "2025, ARESYS S.r.l. — developed under contract with ESA"
release = "4.4.0"

# Extensions
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",        # NumPy-style docstrings
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "myst_parser",                # Markdown support
]

# Napoleon settings
napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_include_private_with_doc = False

# Theme
html_theme = "sphinx_rtd_theme"

# Autodoc settings
autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "show-inheritance": True,
}
autodoc_mock_imports = [
    "arepytools",
    "bps.common",
    "bps.transcoder",
    "numba",
    "netCDF4",
]

# Intersphinx
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable", None),
}

# Source
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
master_doc = "index"
