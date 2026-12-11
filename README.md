# IberoPrint3D: Information Security Risk Assessment and Treatment

AGRSI 2026–2027, Group 6 (profile G06).

## Repository layout

| Folder | Contents |
|---|---|
| `report/` | The LaTeX report: the main work (see below). |
| `workbook/` | `Calculations.xlsx` (the workbook we submit) and the supporting workbooks `Additional_info.xlsx`, `Part1_Risk_Register.xlsx` and `Part3_Recommendations.xlsx`. |
| `cibercheckup/` | The CiberCheckUp export (`CiberCheckUp_Resultados.pdf`, submitted as evidence), the full result image and the evidence for each answer. |
| `course-material/` | The assignment brief and the QNRCS (English edition). |
| `oral-discussion/` | Tips for the oral discussion on 17 Dec. |
| `drafts/` | The Markdown and Word drafts of each part, written before the LaTeX report. Kept for reference; the report is now the source. |
| `archive/` | Old notes, sources and scripts that are no longer used, waiting for the group to confirm they can be deleted (see `archive/README.md`). |

`TODO.md` lists what is left to do before submission.

## Report

The report source is in `report/`:

- `Report.tex`: the main file; it only lists the sections in order.
- `style.tex`: the shared look (fonts, colours, headings, header and footer, tables). Change the style here, not in the section files.
- `sections/`: one file per section and appendix, with its owner named at the top. Edit these.
- `figures/`: images used by the report.

### Compiling the report

The report must be built with **XeLaTeX** (not pdfLaTeX): it uses `fontspec` for system fonts and has Unicode characters (`€`, `→`, `−`) in the source. No BibTeX step is needed; the references are written by hand.

From the `report/` folder:

```bash
cd report
latexmk -xelatex Report.tex
```

Without `latexmk`, run XeLaTeX twice (the second run settles the PDF bookmarks and links):

```bash
cd report
xelatex Report.tex
xelatex Report.tex
```

The output is `report/Report.pdf`.

**Fonts.** The report uses Cambria and Calibri where they are installed (Windows), and otherwise falls back to Caladea and Carlito, which have the same metrics, so the layout does not change. On Fedora these come from the `google-crosextra-caladea-fonts` and `google-carlito-fonts` packages; on Debian/Ubuntu from `fonts-crosextra-caladea` and `fonts-crosextra-carlito`.

**VS Code (LaTeX Workshop).** Choose the "latexmk (xelatex)" recipe; the default pdfLaTeX recipe fails on `fontspec`.
