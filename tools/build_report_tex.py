"""Build report/Report.tex (and Report.pdf with xelatex) from the group's Markdown sections.

Reads the Markdown sections in report order; no content changes.
Usage: python tools/build_report_tex.py <project root> [--no-pdf]
"""
import os, re, shutil, subprocess, sys

ROOT = sys.argv[1]
OUTDIR = os.path.join(ROOT, "report")
TEX = os.path.join(OUTDIR, "Report.tex")

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").split("\n")

# ---------- inline Markdown -> LaTeX ----------
SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
           "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}

def esc(s):
    s = "".join(SPECIAL.get(c, c) for c in s)
    s = re.sub(r'"([^"]*)"', lambda m: "``" + m.group(1) + "''", s)  # typographic quotes
    s = s.replace('"', "''")  # unpaired quote left by an inline split
    s = re.sub(r"(?<=\w)/(?=\w)", lambda m: "/\\allowbreak{}", s)  # let a/b break after the slash
    s = re.sub(r"(?<![\w.])-(?=€|\d)", "−", s)  # a minus sign, not a hyphen, before negative numbers
    return s

def esc_url(u):
    return u.replace("\\", "/").replace("%", r"\%").replace("#", r"\#")

INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|<https?://[^>]+>|https?://[^\s)]+)")

def inline(text):
    out = []
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            out.append(r"\textbf{" + inline(part[2:-2]) + "}")
        elif part.startswith("`") and part.endswith("`"):
            out.append(r"\texttt{" + esc(part[1:-1]) + "}")
        elif part.startswith("<http"):
            out.append(r"\url{" + esc_url(part[1:-1]) + "}")
        elif part.startswith("http"):
            trail = ""
            while part and part[-1] in ".,;:":
                trail = part[-1] + trail; part = part[:-1]
            out.append(r"\url{" + esc_url(part) + "}" + esc(trail))
        elif part.startswith("[") and "](" in part:
            t, u = part[1:part.index("](")], part[part.index("](") + 2:-1]
            out.append(r"\href{" + esc_url(u) + "}{" + inline(t) + "}" if u.startswith("http") else inline(t))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            out.append(r"\emph{" + inline(part[1:-1]) + "}")
        else:
            out.append(esc(part))
    return "".join(out)

# ---------- blocks ----------
body = []
TABLE_WIDTH_CM = 16.0  # text width
emit = body.append

def heading(text, level):
    cmd = {1: "section", 2: "subsection", 3: "subsubsection"}[level]
    # unstarred, so hyperref puts a link target on the heading itself (secnumdepth 0 hides the numbers;
    # the numbers are part of the heading text)
    emit(f"\\{cmd}{{{inline(text)}}}")

NUM = re.compile(r"^[-−+]?\s*(€\s*)?[\d.,]+\s*(%|/yr|yr|years?)?$|^[-—–]$")

def table(rows, caption=None):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    ncol = max(len(r) for r in cells)
    cells = [r + [""] * (ncol - len(r)) for r in cells]
    plain = lambda s: re.sub(r"[*`]", "", s)
    # widths in cm: the longest word (or whole number) sets a floor, average text length shares the rest
    char_cm = 0.13 if ncol >= 6 else 0.15
    pad = 0.14  # X column widths already exclude the cell padding; this is a small safety margin
    floor, share = [], []
    for ci in range(ncol):
        col = [plain(r[ci]) for r in cells]
        body_col = col[1:] or col
        longest = max((len(w) for c in body_col for w in c.split()), default=1)
        if any("**" in r[ci] for r in cells[1:]):
            longest *= 1.12  # bold text is wider
        head_longest = max((len(w) for w in col[0].split()), default=1)
        longest = max(longest, head_longest * 1.12)  # header row is bold
        if all(NUM.match(c) for c in body_col if c):
            longest = max(longest, 1.12 * max((len(c) for c in body_col), default=1))
        avg = sum(len(c) for c in body_col) / len(body_col)
        floor.append(min(longest * char_cm + pad, 3.5))
        share.append(max(avg, 3) ** 0.8)
    # columns whose proportional share is below their floor are pinned at the floor;
    # only the remaining (long-text) columns share what is left of the width
    width = TABLE_WIDTH_CM - 2 * 0.14 * ncol  # minus the cell padding
    pinned = set()
    while True:
        free = [i for i in range(ncol) if i not in pinned]
        room = width - sum(floor[i] for i in pinned)
        tot = sum(share[i] for i in free) or 1
        newly = {i for i in free if room * share[i] / tot < floor[i]}
        if not newly or len(pinned | newly) == ncol:
            break
        pinned |= newly
    cm = [floor[i] if i in pinned else max(floor[i], room * share[i] / tot) for i in range(ncol)]
    hs = [ncol * c / sum(cm) for c in cm]
    spec = []
    for ci, h in enumerate(hs):
        body_cells = [plain(r[ci]) for r in cells[1:] if plain(r[ci])]
        numeric = body_cells and all(NUM.match(c) for c in body_cells)
        align = r"\RaggedLeft" if numeric else r"\RaggedRight"
        spec.append(f">{{{align}\\arraybackslash\\hsize={h:.3f}\\hsize}}X")
    size = r"\footnotesize" if ncol >= 6 else r"\small"
    emit(r"\begingroup" + size + r"\setlength{\tabcolsep}{4pt}")
    emit(r"\begin{xltabular}{\linewidth}{" + "".join(spec) + "}")
    if caption:
        emit(r"\caption*{" + inline(caption) + r"}\\")
    head = " & ".join(r"\textbf{" + inline(c.strip("*") if c.startswith("**") and c.endswith("**") else c) + "}" for c in cells[0])
    # a black rule under every row, so each row reads as its own line
    emit(r"\hline " + head + r" \\ \hline \endfirsthead")
    emit(r"\hline " + head + r" \\ \hline \endhead")
    for r in cells[1:]:
        emit(" & ".join(inline(c) for c in r) + r" \\ \hline")
    emit(r"\end{xltabular}\endgroup")

CAPTION = re.compile(r"^\*\*((Table|Figure) [0-9A-Z]+(\.\d+)*\.?\s.*)\*\*$")

def render(lines, heading_map=None, skip_sections=(), skip_line=lambda l: False):
    i, skipping, pending_caption = 0, False, None
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            text = m.group(2).strip()
            skipping = any(text.startswith(s) for s in skip_sections)
            if not skipping:
                if heading_map and text in heading_map:
                    text = heading_map[text]
                if text is not None:
                    heading(text, min(len(m.group(1)), 3))
            i += 1; continue
        if skipping or skip_line(l) or l.strip() in ("---", "") or l.lstrip().startswith(">"):
            i += 1; continue
        mc = CAPTION.match(l.strip())
        if mc:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].lstrip().startswith("|"):
                pending_caption = mc.group(1); i = j; continue
        if l.lstrip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i]); i += 1
            table(block, pending_caption); pending_caption = None; continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", l):
            i = render_list(lines, i); continue
        emit(inline(l.strip()) + "\n")
        i += 1

def render_list(lines, i):
    stack = []  # (indent, env)
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
        if not m:
            break
        ind, env = len(m.group(1)), ("itemize" if m.group(2) in "-*" else "enumerate")
        while stack and ind < stack[-1][0]:
            emit(f"\\end{{{stack.pop()[1]}}}")
        if not stack or ind > stack[-1][0]:
            stack.append((ind, env)); emit(f"\\begin{{{env}}}")
        elif env != stack[-1][1]:
            emit(f"\\end{{{stack.pop()[1]}}}"); stack.append((ind, env)); emit(f"\\begin{{{env}}}")
        emit(r"\item " + inline(m.group(3)))
        i += 1
    while stack:
        emit(f"\\end{{{stack.pop()[1]}}}")
    emit("")
    return i

# ---------- content, in report order ----------
render(read("Andre_Part2/R1_Introduction_Method_draft.md"),
       {"R1. Introduction and method (draft for André Crispim)": "1. Introduction and method"},
       skip_sections=("References",))
render(read("Francisco_Part1/R2_Risk_Assessment_draft.md"),
       {"R2. Risk assessment (draft, Francisco Dias)": "2. Risk assessment"}, skip_sections=("Sources",))
render(read("Controls(0.1)_en.md"),
       {"The Controls X1 and X2": "3. Additional controls X1 and X2",
        "X1 — Off-site backup (ISO/IEC 27002:2022, control 8.13)": "3.1 X1: Off-site backup (ISO/IEC 27002:2022, control 8.13)",
        "X2 — Annual supplier security review (ISO/IEC 27002:2022, control 5.22)": "3.2 X2: Annual supplier security review (ISO/IEC 27002:2022, control 5.22)",
        "Summary (built from the text above)": "3.3 Summary of X1 and X2"},
       skip_sections=("References",))
render(read("Joao_Part3/R4_Recommendations_draft.md"), {"R4. Recommendations A, B and C": "4. Recommendations A, B and C"})
render(read("Tiago_Part4/R5_capability_analysis_draft.md"),
       {"R5. Capability analysis (draft v4, Tiago, 5 Dec 2026)": "5. Capability analysis"},
       skip_line=lambda l: l.startswith("Target: about") or l.startswith("Framework: QNRCS version 1.0 (CNCS; English edition April 2020), files"))
render(read("Joao_Part3/R6_Conclusion_draft.md"), {"R6. Conclusion": "6. Conclusion"})
emit(r"\label{endofmain}")

emit(r"\clearpage")
render(read("References.md"), skip_line=lambda l: l.startswith("Single reference list for the report."))

emit(r"\clearpage\appendixpart")
render(read("Francisco_Part1/Appendix_A_Risk_Register.md"), skip_sections=("Sources",))
emit(r"\clearpage")
render(read("Joao_Part3/Appendix_Calculations_Part3.md"))
emit(r"\clearpage")
render(read("Tiago_Part4/CiberCheckUp_responses_evidence.md"), skip_sections=("Check notes",),
       skip_line=lambda l: l.startswith('Draft for the "CiberCheckUp evidence" appendix'))
if os.path.exists(os.path.join(ROOT, "Tiago_Part4", "CiberCheckUp_Results_summary.png")):
    # result panel of the export only (the answered questions are in the export file itself)
    emit(r"\begin{center}\captionof*{figure}{Figure C.1. Tool result (export of 4 Dec 2026)}")
    emit(r"\includegraphics[width=0.42\linewidth]{../Tiago_Part4/CiberCheckUp_Results_summary.png}\end{center}")
emit(r"\clearpage")
render(read("Tiago_Part4/Appendix_D_Capability_Matrix.md"))
emit(r"\clearpage")
render(read("Andre_Part2/Tools_Declaration_draft.md"),
       {"Tools declaration (draft for André Crispim)": "Appendix E. Tools declaration"})

# ---------- preamble and cover ----------
PREAMBLE = r"""% Generated by tools/build_report_tex.py from the Markdown sections. Edit the .md files, not this file.
\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\IfFontExistsTF{Cambria}{\setmainfont{Cambria}}{\setmainfont{Caladea}}% Caladea/Carlito are metric-compatible
\IfFontExistsTF{Calibri}{\setsansfont{Calibri}}{\setsansfont{Carlito}}
\usepackage[a4paper,margin=2.5cm,headheight=14pt]{geometry}
\usepackage{xcolor}
\definecolor{fcblue}{RGB}{12,77,162}
\definecolor{rulegrey}{gray}{0.55}
\usepackage{graphicx,booktabs,array,xltabular,ragged2e,microtype}
\usepackage[hang,flushmargin]{footmisc}
\usepackage{enumitem}
\setlist{nosep,topsep=2pt,leftmargin=1.4em}
\setlist[itemize]{label={\color{fcblue}\small\textbullet}}
\usepackage{caption}
\captionsetup{font={small,bf,color=fcblue},justification=raggedright,singlelinecheck=false,skip=4pt}
\captionsetup[longtable]{position=above}
\usepackage{titlesec}
\titleformat{\section}{\sffamily\Large\bfseries\color{fcblue}}{}{0pt}{\phantomsection}[{\color{fcblue}\titlerule[0.6pt]}]
\titleformat{\subsection}{\sffamily\large\bfseries\color{fcblue}}{}{0pt}{\phantomsection}
\titleformat{\subsubsection}{\sffamily\normalsize\bfseries\color{fcblue!85!black}}{}{0pt}{\phantomsection}
\titlespacing*{\section}{0pt}{14pt}{6pt}
\titlespacing*{\subsection}{0pt}{10pt}{3pt}
\titlespacing*{\subsubsection}{0pt}{8pt}{2pt}
\setcounter{secnumdepth}{0}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt plus 1pt}
\setlength{\emergencystretch}{1.5em}
\renewcommand{\arraystretch}{1.18}
\setlength{\LTpre}{4pt}\setlength{\LTpost}{6pt}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\footnotesize\color{rulegrey}AGRSI 2026--2027 \textperiodcentered{} IberoPrint3D}
\fancyhead[R]{\sffamily\footnotesize\color{rulegrey}Group 6 (profile G06)}
\fancyfoot[C]{\sffamily\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\headrule}{{\color{rulegrey!60}\hrule width\headwidth height\headrulewidth}}
\usepackage{xurl}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=fcblue,urlcolor=fcblue,citecolor=fcblue,
  pdftitle={IberoPrint3D: Information Security Risk Assessment and Treatment},
  pdfauthor={André Crispim, Francisco Dias, João Azevedo, Tiago Candeias},bookmarksnumbered=false}
\urlstyle{same}
\newcommand{\appendixpart}{}
\begin{document}
"""

COVER = r"""\begin{titlepage}
\centering\sffamily
{\large University of Lisbon\par}\vspace{6pt}
{\large Faculty of Sciences of the University of Lisbon\par}\vspace{6pt}
{\large Department of Informatics\par}
\vspace{2.2cm}
\includegraphics[height=6.2cm]{figures/fcul_logo.png}\par
\vspace{2.2cm}
{\Large\bfseries\color{fcblue} Information Security Risk Analysis and Management (AGRSI)\par}
\vspace{10pt}
{\large Academic year 2026--2027\par}
\vspace{1.1cm}
{\rmfamily\LARGE IberoPrint3D\par}\vspace{4pt}
{\rmfamily\large Information Security Risk Assessment and Treatment\par}
\vspace{1.1cm}
{\large\bfseries Group 6 \textperiodcentered{} profile G06\par}
\vspace{0.7cm}
\begin{tabular}{l@{\hspace{1.2cm}}r}
André Crispim & n.\textordmasculine{} 68022\\[3pt]
Francisco Dias & n.\textordmasculine{} 68462\\[3pt]
João Azevedo & n.\textordmasculine{} 68049\\[3pt]
Tiago Candeias & n.\textordmasculine{} 67976\\
\end{tabular}
\vfill
{\normalsize Lisbon, 13 December 2026\par}
\end{titlepage}
\setcounter{page}{1}
"""

os.makedirs(OUTDIR, exist_ok=True)
with open(TEX, "w", encoding="utf-8", newline="\n") as f:
    f.write(PREAMBLE + COVER + "\n".join(body) + "\n\\end{document}\n")
print("saved", TEX)

if "--no-pdf" not in sys.argv:
    for _ in range(2):  # second pass settles references and bookmarks
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "Report.tex"],
                           cwd=OUTDIR, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print(r.stdout[-3000:]); sys.exit("xelatex failed")
    print("saved", os.path.join(OUTDIR, "Report.pdf"))
