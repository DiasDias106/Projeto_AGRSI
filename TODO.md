# To do before submission

## Clarity pass over the whole report (do this last)

Once the content of every section is final, reread the whole report (`report/sections/`) and rewrite any sentence that is hard to follow.

- Use simple English, but stay precise. Above all, the text must be clear.
- Replace compressed phrases with full sentences. For example, Section 1.3 used to say "Every number is brief data or a labelled group assumption"; it now says where the numbers come from in plain words.
- Change wording only: keep every number, decision and reference as it is.
- Keep each rewrite about the same length: the main text must stay within 10 pages.
- Keep the underlined key phrases (`\key{...}`) meaningful after the rewrite.
- One commit per section, so each owner can review their own part.

Known examples to start with:

- Section 3.1: "X1 keeps a positive NPV up to about €374 per day".
- Section 4.2: the CVSS note.
- Section 6: "The X1 and X2 effects and costs, the new-risk frequencies and the D3 path shares are assumptions".

## Smaller font in Table D.1 (Appendix D)

Idea: set Table D.1 to `\footnotesize` so its six columns wrap less. It now fits on one page at `\small` only with tight column widths and `\arraystretch` 1.0.
