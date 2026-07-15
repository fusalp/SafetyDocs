from pathlib import Path
import sys

project = "Technical Safety Concept"
author = "Automotive Engineering Lab"
copyright="2026"

extensions = [
    "myst_parser", 
    "sphinx_needs",
]
from pathlib import Path
import sys

project = "Technical Safety Concept"
author = "Automotive Engineering Lab"
copyright = "2026"

extensions = [
    "myst_parser",
    "sphinx_needs",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

root_doc = "index"

exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]

html_theme = "alabaster"

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "fieldlist",
]

# ---------------------------------------------------------
# sphinx-needs configuration
# ---------------------------------------------------------

needs_types = [
    {
        "directive": "safety_goal",
        "title": "Safety Goal",
        "prefix": "SG_",
        "color": "#FADBD8",
        "style": "node",
    },
    {
        "directive": "fsr",
        "title": "Functional Safety Requirement",
        "prefix": "FSR_",
        "color": "#FCF3CF",
        "style": "node",
    },
    {
        "directive": "tsr",
        "title": "Technical Safety Requirement",
        "prefix": "TSR_",
        "color": "#D6EAF8",
        "style": "node",
    },
    {
        "directive": "safety_mechanism",
        "title": "Safety Mechanism",
        "prefix": "SM_",
        "color": "#D5F5E3",
        "style": "node",
    },
    {
        "directive": "assumption",
        "title": "Assumption",
        "prefix": "ASM_",
        "color": "#E8DAEF",
        "style": "node",
    },
    {
        "directive": "verification",
        "title": "Verification",
        "prefix": "VER_",
        "color": "#D4E6F1",
        "style": "node",
    },
]

needs_fields = {
    "status": {
        "description": "Lifecycle status",
        "schema": {
            "enum": [
                "draft",
                "review",
                "approved",
                "rejected",
            ],
        },
        "nullable": False,
        "default": "draft",
    },

    "asil": {
        "description": "Automotive Safety Integrity Level",
        "schema": {
            "type": "string",
            "enum": [
                "QM",
                "ASIL A",
                "ASIL B",
                "ASIL C",
                "ASIL D",
            ],
        },
        "nullable": True,
        "default": None,
    },

    "owner": {
        "description": "Responsible owner or team",
        "schema": {
            "type": "string",
        },
        "nullable": True,
        "default": None,
    },

    "allocation": {
        "description": "Allocated architectural element",
        "schema": {
            "type": "string",
        },
        "nullable": True,
        "default": None,
    },

    "verification_method": {
        "description": "Verification method",
        "schema": {
            "type": "string",
            "enum": [
                "Review",
                "Analysis",
                "Inspection",
                "Unit test",
                "Integration test",
                "System test",
                "Vehicle test",
                "Fault injection",
                "Simulation",
            ],
        },
        "nullable": True,
        "default": None,
    },

    "ftti": {
        "description": "Fault Tolerant Time Interval",
        "schema": {
            "type": "string",
        },
        "nullable": True,
        "default": None,
    },

    "rationale": {
        "description": "Requirement rationale",
        "schema": {
            "type": "string",
        },
        "nullable": True,
        "default": None,
    },
}

needs_links = {
    "derives_from": {
        "incoming": "is derived by",
        "outgoing": "derives from",
        "copy": False,
        "color": "#C68A00",
    },
    "implemented_by": {
        "incoming": "implements",
        "outgoing": "implemented by",
        "copy": False,
        "color": "#2E86C1",
    },
    "verified_by": {
        "incoming": "verifies",
        "outgoing": "verified by",
        "copy": False,
        "color": "#239B56",
    },
}

needs_id_required = True
needs_id_regex = r"^[A-Z][A-Z0-9_-]{2,}$"

# Minimal layout improves LaTeX/PDF stability.
needs_default_layout = "focus"
needs_default_style = None
# ---------------------------------------------------------
# PDF configuration
# ---------------------------------------------------------

latex_engine = "xelatex"

latex_documents = [
    (
        "index",
        "TechnicalSafetyConcept.tex",
        "Technical Safety Concept",
        "Automotive Engineering Lab",
        "manual",
    ),
]

latex_elements = {
    "papersize": "a4paper",
    "pointsize": "10pt",
    "classoptions": ",openany",

    "fontpkg": r"""
\usepackage{tgtermes}
\usepackage{tgheros}
\usepackage{lmodern}
\renewcommand{\ttdefault}{lmtt}
""",

    "preamble": r"""
\usepackage{longtable}
\usepackage{booktabs}
\usepackage{array}
\usepackage{xcolor}

\definecolor{TSCBlue}{HTML}{17365D}
\definecolor{TSCLightBlue}{HTML}{D9EAF7}

\usepackage{titlesec}
\titleformat{\chapter}
  {\normalfont\huge\bfseries\color{TSCBlue}}
  {\thechapter}
  {1em}
  {}
""",
}