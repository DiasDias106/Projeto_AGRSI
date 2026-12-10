# IberoPrint3D: Information Security Risk Assessment and Treatment

AGRSI 2026–2027, Group 6 (profile G06).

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
