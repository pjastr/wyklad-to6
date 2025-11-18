import os
import sys
from datetime import datetime

# -- Path setup --------------------------------------------------------------
# Add project root to sys.path so autodoc can find project modules.
CURRENT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, os.pardir, os.pardir))
sys.path.insert(0, PROJECT_ROOT)

# -- Project information -----------------------------------------------------
project = 'PythonProject3 – Selenium POM'
author = 'Project Authors'
release = '0.1.0'
year = datetime.now().year

# -- General configuration ---------------------------------------------------
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',  # Google/NumPy style docstrings
    'sphinx.ext.viewcode',
    'sphinx.ext.autosummary',
]

# Display type hints in the docs (no extra extension needed)
autodoc_typehints = 'description'  # move types from signature into description

autosummary_generate = True

templates_path = ['_templates']
exclude_patterns = []

# Napoleon settings (keep defaults, but explicit for clarity)
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = False
napoleon_use_admonition_for_examples = False
napoleon_use_admonition_for_notes = False
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
