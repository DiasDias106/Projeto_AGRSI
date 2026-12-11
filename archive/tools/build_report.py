"""Assemble Report_draft.docx from the group's Markdown sections (no content changes)."""
import re, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "Report_draft.docx")

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").split("\n")

# ---------- document setup ----------
doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(2.5))
st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.08
for lvl, size in ((1, 15), (2, 12.5), (3, 11)):
    h = doc.styles[f"Heading {lvl}"]
    h.font.name = "Calibri"; h.font.size = Pt(size); h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h.paragraph_format.space_before = Pt(10 if lvl == 1 else 8); h.paragraph_format.space_after = Pt(4)

# page numbers in footer
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run()
for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    if t:
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r._r.append(e)
    else:
        e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r._r.append(e)

INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|<https?://[^>]+>)")

def add_inline(par, text, size=None, bold=False):
    for part in INLINE.split(text):
        if not part:
            continue
        b, i, t = bold, False, part
        if part.startswith("**") and part.endswith("**"):
            b, t = True, part[2:-2]
        elif part.startswith("`") and part.endswith("`"):
            t = part[1:-1]
        elif part.startswith("<http"):
            t = part[1:-1]
        elif part.startswith("[") and "](" in part:
            t = part[1:part.index("](")]
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            i, t = True, part[1:-1]
        run = par.add_run(t); run.bold = b or None; run.italic = i or None
        if size: run.font.size = Pt(size)

def add_table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    ncol = max(len(r) for r in cells)
    t = doc.add_table(rows=len(cells), cols=ncol)
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    size = 8 if ncol >= 6 else 9
    # column widths proportional to content: longest word sets a floor, total text sets the share
    plain = lambda s: re.sub(r"[*`]", "", s)
    total_cm = 16.0
    need = []
    for ci in range(ncol):
        col = [plain(r[ci]) if ci < len(r) else "" for r in cells]
        longest_word = max((len(w) for c in col for w in c.split()), default=1)
        chars = sum(len(c) for c in col[1:]) / max(1, len(col) - 1)
        need.append((max(longest_word, 3), max(chars, 3)))
    floor = [min(w * 0.17 + 0.3, 3.5) for w, _ in need]
    rest = max(0.0, total_cm - sum(floor))
    share = [c ** 0.8 for _, c in need]
    widths = [f + rest * s / sum(share) for f, s in zip(floor, share)]
    scale = total_cm / sum(widths)
    widths = [Cm(w * scale) for w in widths]
    t.autofit = False
    for ri, row in enumerate(cells):
        for ci in range(ncol):
            cell = t.cell(ri, ci)
            cell.width = widths[ci]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_inline(p, row[ci] if ci < len(row) else "", size=size, bold=(ri == 0))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def render(lines, heading_map=None, skip_sections=(), skip_line=lambda l: False, base=1):
    """heading_map: dict original heading text -> new text (or None to keep)."""
    i, skipping = 0, False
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
                    doc.add_heading(text, level=min(len(m.group(1)) - 1 + base, 3))
            i += 1; continue
        if skipping or skip_line(l) or l.strip() in ("---", ""):
            i += 1; continue
        if l.lstrip().startswith(">"):
            i += 1; continue
        if l.lstrip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i]); i += 1
            add_table(block); continue
        mb = re.match(r"^(\s*)[-*]\s+(.*)$", l)
        mn = re.match(r"^(\s*)\d+\.\s+(.*)$", l)
        if mb or mn:
            mm = mb or mn
            style = "List Bullet" if mb else "List Number"
            if len(mm.group(1)) >= 2:
                style += " 2"
            p = doc.add_paragraph(style=style); p.paragraph_format.space_after = Pt(2)
            add_inline(p, mm.group(2)); i += 1; continue
        p = doc.add_paragraph(); add_inline(p, l.strip()); i += 1

def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ---------- cover ----------
for _ in range(6):
    doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("IberoPrint3D: Information Security Risk Assessment and Treatment"); r.bold = True; r.font.size = Pt(20)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Análise e Gestão do Risco em Sistemas de Informação (AGRSI) 2026–2027"); r.font.size = Pt(13)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Group 6, profile G06: 85 pieces/day, €3,000 per disclosed project, €25,000 budget per recommendation"); r.font.size = Pt(11)
doc.add_paragraph()
for name in ("André Crispim (68022)", "Francisco Dias (68462)", "João Azevedo (68049)", "Tiago Candeias (67976)"):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run(name).font.size = Pt(12)
doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Faculdade de Ciências da Universidade de Lisboa, 13 December 2026").font.size = Pt(11)
page_break()

# ---------- main text (sections 1-6) ----------
r1 = read("Andre_Part2/R1_Introduction_Method_draft.md")
render(r1, {"R1. Introduction and method (draft for André Crispim)": "1. Introduction and method"},
       skip_sections=("References",))

r2 = read("Francisco_Part1/R2_Risk_Assessment_draft.md")
render(r2, {"R2. Risk assessment (draft, Francisco Dias)": "2. Risk assessment"},
       skip_sections=("Sources",))

r3 = read("Controls(0.1)_en.md")
render(r3, {"The Controls X1 and X2": "3. Additional controls X1 and X2",
            "X1 — Off-site backup (ISO/IEC 27002:2022, control 8.13)": "3.1 X1: Off-site backup (ISO/IEC 27002:2022, control 8.13)",
            "X2 — Annual supplier security review (ISO/IEC 27002:2022, control 5.22)": "3.2 X2: Annual supplier security review (ISO/IEC 27002:2022, control 5.22)",
            "Summary (built from the text above)": "3.3 Summary of X1 and X2"},
       skip_sections=("References",))

r4 = read("Joao_Part3/R4_Recommendations_draft.md")
render(r4, {"R4. Recommendations A, B and C": "4. Recommendations A, B and C"})

r5 = read("Tiago_Part4/R5_capability_analysis_draft.md")
render(r5, {"R5. Capability analysis (draft v4, Tiago, 5 Dec 2026)": "5. Capability analysis"},
       skip_line=lambda l: l.startswith("Target: about") or l.startswith("Framework: QNRCS version 1.0 (CNCS; English edition April 2020), files"),
       )

r6 = read("Joao_Part3/R6_Conclusion_draft.md")
render(r6, {"R6. Conclusion": "6. Conclusion"})

# ---------- references ----------
page_break()
render(read("References.md"),
       skip_line=lambda l: l.startswith("Single reference list for the report."))

# ---------- appendices ----------
page_break()
render(read("Francisco_Part1/Appendix_A_Risk_Register.md"), skip_sections=("Sources",))
page_break()
render(read("Joao_Part3/Appendix_Calculations_Part3.md"))
page_break()
evid = read("Tiago_Part4/CiberCheckUp_responses_evidence.md")
render(evid, skip_sections=("Check notes",),
       skip_line=lambda l: l.startswith('Draft for the "CiberCheckUp evidence" appendix'))
png = os.path.join(ROOT, "Tiago_Part4", "CiberCheckUp_Results.png")
if os.path.exists(png):
    doc.add_heading("Tool result (export of 4 Dec 2026)", level=2)
    doc.add_picture(png, width=Cm(15))
page_break()
render(read("Tiago_Part4/Appendix_D_Capability_Matrix.md"))
page_break()
decl = read("Andre_Part2/Tools_Declaration_draft.md")
render(decl, {"Tools declaration (draft for André Crispim)": "Appendix E. Tools declaration"})

doc.save(OUT)
print("saved", OUT)
