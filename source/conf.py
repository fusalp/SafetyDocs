from __future__ import annotations

from pathlib import Path

CONF_DIR = Path(__file__).resolve().parent
PROJECT_DIR = CONF_DIR.parent
TOOLS_DIR = PROJECT_DIR / "tools"
PLANTUML_JAR = TOOLS_DIR / "plantuml.jar"

project = "Technical Safety Concept"
author = "Automotive Engineering Lab"
copyright = "2026, Automotive Engineering Lab"
version = "0.1"
release = "0.1"

extensions = [
    "myst_parser",
    "sphinx_needs",
    "sphinxcontrib.plantuml",
]

templates_path = ["_templates"]
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "_includes/**",
]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
language = "en"
nitpicky = False
numfig = True
numfig_format = {
    "figure": "Figure %s",
    "table": "Table %s",
    "code-block": "Listing %s",
    "section": "Section %s",
}
highlight_language = "text"
pygments_style = "sphinx"

myst_enable_extensions = ["colon_fence", "deflist", "fieldlist"]
myst_heading_anchors = 3

# =============================================================================
# PlantUML configuration
# =============================================================================

DIAGRAMS_DIR = CONF_DIR / "diagrams"

if not PLANTUML_JAR.exists():
    raise FileNotFoundError(
        f"PlantUML JAR was not found: {PLANTUML_JAR}"
    )

if not DIAGRAMS_DIR.exists():
    raise FileNotFoundError(
        f"PlantUML diagrams directory was not found: {DIAGRAMS_DIR}"
    )

plantuml = (
    f'java '
    f'-Djava.awt.headless=true '
    f'-Dfile.encoding=UTF-8 '
    f'-Dplantuml.include.path="{DIAGRAMS_DIR.as_posix()}" '
    f'-jar "{PLANTUML_JAR.as_posix()}"'
)

plantuml_output_format = "png"
plantuml_latex_output_format = "png"
plantuml_syntax_error_image = True

needs_types = [
    {"directive": "safety_goal", "title": "Safety Goal", "prefix": "SG_", "color": "#F4CCCC", "style": "node"},
    {"directive": "fsr", "title": "Functional Safety Requirement", "prefix": "FSR_", "color": "#FFF2CC", "style": "node"},
    {"directive": "tsr", "title": "Technical Safety Requirement", "prefix": "TSR_", "color": "#D9EAF7", "style": "node"},
    {"directive": "safety_mechanism", "title": "Safety Mechanism", "prefix": "SM_", "color": "#D9EAD3", "style": "node"},
    {"directive": "verification", "title": "Verification Item", "prefix": "VER_", "color": "#D9D2E9", "style": "node"},
    {"directive": "assumption", "title": "Assumption", "prefix": "ASM_", "color": "#FCE5CD", "style": "node"},
    {"directive": "external_requirement", "title": "External Requirement", "prefix": "EXT_", "color": "#EDEDED", "style": "node"},
]

needs_fields = {
    "status": {
        "description": "Lifecycle status",
        "schema": {"type": "string", "enum": ["draft", "in_review", "approved", "rejected", "obsolete"]},
        "nullable": False,
        "default": "draft",
    },
    "asil": {
        "description": "Automotive Safety Integrity Level",
        "schema": {"type": "string", "enum": ["QM", "ASIL A", "ASIL B", "ASIL C", "ASIL D"]},
        "nullable": True,
        "default": None,
    },
    "owner": {"description": "Responsible owner or team", "schema": {"type": "string"}, "nullable": True, "default": None},
    "allocation": {"description": "Allocated architectural element", "schema": {"type": "string"}, "nullable": True, "default": None},
    "purpose": {"description": "Reason why the requirement or mechanism exists", "schema": {"type": "string"}, "nullable": True, "default": None},
    "verification_method": {
        "description": "Planned verification method",
        "schema": {"type": "string", "enum": ["Review", "Analysis", "Inspection", "Unit test", "Integration test", "System test", "Vehicle test", "Fault injection", "Simulation"]},
        "nullable": True,
        "default": None,
    },
    "ftti": {"description": "Fault Tolerant Time Interval", "schema": {"type": "string"}, "nullable": True, "default": None},
    "fdti": {"description": "Fault Detection Time Interval", "schema": {"type": "string"}, "nullable": True, "default": None},
    "fhti": {"description": "Fault Handling Time Interval", "schema": {"type": "string"}, "nullable": True, "default": None},
    "fault_reaction_time": {"description": "Maximum time available for the defined fault reaction", "schema": {"type": "string"}, "nullable": True, "default": None},
    "safe_state": {"description": "Safe state associated with the requirement", "schema": {"type": "string"}, "nullable": True, "default": None},
    "rationale": {"description": "Requirement rationale", "schema": {"type": "string"}, "nullable": True, "default": None},
    "revision": {"description": "Requirement revision", "schema": {"type": "string"}, "nullable": True, "default": None},
    "product_capability": {"description": "Product Capability to which the item belongs", "schema": {"type": "string"}, "nullable": True, "default": None},
    "component": {"description": "Architectural component to which the item belongs", "schema": {"type": "string"}, "nullable": True, "default": None},
}

needs_links = {
    "derives_from": {"incoming": "is derived by", "outgoing": "derives from", "copy": False, "color": "#C68A00"},
    "implemented_by": {"incoming": "implements", "outgoing": "implemented by", "copy": False, "color": "#2E86C1"},
    "verified_by": {"incoming": "verifies", "outgoing": "verified by", "copy": False, "color": "#239B56"},
    "mitigated_by": {"incoming": "mitigates", "outgoing": "mitigated by", "copy": False, "color": "#A93226"},
    "allocated_to": {"incoming": "receives allocation from", "outgoing": "allocated to", "copy": False, "color": "#7D3C98"},
}

needs_id_required = True
needs_id_regex = r"^[A-Z][A-Z0-9_-]{2,}$"
needs_default_layout = "focus"
needs_build_json = True
needs_warnings_always_warn = True

html_theme = "alabaster"
html_title = "Technical Safety Concept"
html_static_path = ["_static"]
html_theme_options = {
    "description": "Product Capability Technical Safety Concept",
    "fixed_sidebar": True,
    "sidebar_width": "280px",
    "page_width": "1200px",
    "body_text_align": "left",
}
html_sidebars = {"**": ["about.html", "navigation.html", "relations.html", "searchbox.html"]}

latex_engine = "xelatex"
latex_documents = [
    ("index", "TechnicalSafetyConcept.tex", "Technical Safety Concept", "Automotive Engineering Lab", "manual"),
]
latex_show_urls = "footnote"
latex_show_pagerefs = True
latex_use_xindy = False

latex_elements = {
    "papersize": "a4paper",
    "pointsize": "10pt",
    "classoptions": ",openany",
    "preamble": r"""
\usepackage{longtable}
\usepackage{booktabs}
\usepackage{array}
\usepackage{xcolor}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{lastpage}

\definecolor{TSCBlue}{HTML}{17365D}
\definecolor{TSCLightBlue}{HTML}{D9EAF7}
\definecolor{TSCSuccess}{HTML}{D9EAD3}
\definecolor{TSCWarning}{HTML}{FFF2CC}
\definecolor{TSCDanger}{HTML}{F4CCCC}
\definecolor{TSCGray}{HTML}{F2F2F2}
\definecolor{TSCTextGray}{HTML}{555555}

\sphinxsetup{
  verbatimwithframe=false,
  VerbatimColor={named}{TSCGray},
  TitleColor={named}{TSCBlue},
  InnerLinkColor={named}{TSCBlue},
  OuterLinkColor={named}{TSCBlue},
  warningBgColor={named}{TSCWarning},
  warningBorderColor={named}{TSCBlue}
}

\titleformat{\chapter}
  {\normalfont\huge\bfseries\color{TSCBlue}}
  {\thechapter}
  {1em}
  {}

\titlespacing*{\chapter}{0pt}{-10pt}{24pt}

\titleformat{\section}
  {\normalfont\Large\bfseries\color{TSCBlue}}
  {\thesection}
  {0.8em}
  {}

\titleformat{\subsection}
  {\normalfont\large\bfseries\color{TSCBlue}}
  {\thesubsection}
  {0.8em}
  {}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Technical Safety Concept}
\fancyhead[R]{\small High Performance Core System}
\fancyfoot[L]{\small Version 0.1}
\fancyfoot[C]{\small Internal}
\fancyfoot[R]{\small Page \thepage\ of \pageref{LastPage}}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

\fancypagestyle{plain}{
  \fancyhf{}
  \fancyhead[L]{\small Technical Safety Concept}
  \fancyhead[R]{\small High Performance Core System}
  \fancyfoot[L]{\small Version 0.1}
  \fancyfoot[C]{\small Internal}
  \fancyfoot[R]{\small Page \thepage\ of \pageref{LastPage}}
  \renewcommand{\headrulewidth}{0.4pt}
  \renewcommand{\footrulewidth}{0.4pt}
}

\renewcommand{\arraystretch}{1.15}
\setlength{\tabcolsep}{6pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\raggedbottom
""",
    "maketitle": r"""
\begin{titlepage}
\centering
\vspace*{2.0cm}

{\Large\bfseries\color{TSCBlue}
AUTOMOTIVE ENGINEERING LAB
\par}

\vspace{2.2cm}

{\Huge\bfseries\color{TSCBlue}
Technical Safety Concept
\par}

\vspace{0.6cm}

{\Large
High Performance Core System
\par}

\vspace{0.3cm}

{\large
Product Capability
\par}

\vfill

\begin{tabular}{>{\bfseries}p{4.5cm}p{8cm}}
Document ID: & TSC-PC-001 \\
Version: & 0.1 \\
Status: & Draft \\
Maximum ASIL: & ASIL B \\
Document Owner: & Functional Safety Team \\
Classification: & Internal \\
Standard: & ISO 26262:2018 \\
\end{tabular}

\vfill

{\small Generated using SafetyDocs\par}
\vspace{1cm}
\end{titlepage}
""",
    "tableofcontents": r"""
\tableofcontents
\clearpage
""",
}

man_pages = [
    ("index", "technicalsafetyconcept", "Technical Safety Concept", [author], 1),
]

texinfo_documents = [
    (
        "index",
        "TechnicalSafetyConcept",
        "Technical Safety Concept",
        author,
        "TechnicalSafetyConcept",
        "Product Capability Technical Safety Concept.",
        "Miscellaneous",
    ),
]
