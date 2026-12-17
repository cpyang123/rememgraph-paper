# Remember the Work, Not Just the Lesson

Draft of the ReMemGraph paper for ICML 2027 (abstract January 14, paper January 22).

## Open it in Overleaf

1. New Project, then Import from GitHub (or Upload Project with a zip of this folder).
2. Add the official ICML 2027 style files next to `main.tex`: `icml2027.sty`, `icml2027.bst`, and the
   `fancyhdr.sty`, `algorithm.sty` and `algorithmic.sty` that come in the same zip.
3. Compile `main.tex` with pdfLaTeX.

Until the style files are there, `preamble/standin.tex` gives a plain two-column layout with a red notice,
so the project still compiles. Page count and fonts are only right with the official files.

**This draft has not been compiled yet.** It was written where no LaTeX was available, and checked with
`scripts/check.py` only. Expect a first round of small fixes.

## Layout

```
main.tex                 ties everything together
preamble/macros.tex      names, colours, table cells, draft notes
preamble/standin.tex     stand-in layout, used only while icml2027.sty is missing
sections/                one file per section, appendix_*.tex for the appendix
tables/                  one file per table
figures/                 the four figures as PDF, at their printed size
figures/src/             sources of the figures and build.sh
references.bib
scripts/check.py         checks that need no LaTeX
```

Draft notes are written `\todo{...}` and unfinished table cells `\pending`. Both print in magenta.
`\draftfalse` in `preamble/macros.tex` hides the notes.

## Open items

Results that are still missing:

- Table 1, row "None, highest effort": three cells. Runs are queued for SWE-Bench-CL and
  SWE-ContextBench. Section 4.3 uses an earlier version of the method for this comparison until then.
- Table 1, A-MEM and Graphiti on SWE-ContextBench: runs are queued.
- ChainSWE with only the agent's changes carried over between bugs. Our runner also keeps the reference
  tests of graded bugs (Section 4.5 and Limitations). The headline is provisional until this rerun.
- The last two columns of Table 2 were measured on the version without own evidence, which took task
  outcomes from the grader. Repeat them on the full method, or keep the disclosure in Appendix C.1.
- A second agent model with the full method, and chains that played no part in the design.

Text to complete:

- AI disclosure statement and impact statement: confirm wording and titles against the author
  instructions.
- Link to the anonymized code (Appendix A).
- `wu2025thinking` is cited as a preprint. It has a NeurIPS 2025 listing that may be a workshop version.

## Before submission

- [ ] Compile with the official style, clear every error and warning, and check the eight-page limit.
- [ ] Abstract: one paragraph. It has eight sentences and about 240 words; check the length that the
      author instructions ask for.
- [ ] Figures: all text is 10 pt at printed size and no Type 3 fonts are embedded. Check again after any
      change to a figure.
- [ ] Read the reviews a critical reader would write and answer them in the text.
- [ ] Every author reads every part, the notation above all.
- [ ] Bibliography: capitalization of titles and venues, published versions of preprints.
- [ ] `python3 scripts/check.py` reports no problems and no open items.

## Figures

Each figure is drawn at its printed size, so it is included without scaling. To rebuild all four:

```
cd figures/src
PY=<python with matplotlib> CHROME=<chrome or chromium> bash build.sh [folder for PNG previews]
```

`gain_split.json` holds the numbers of Figure 4.

The sources use Nimbus Sans and Nimbus Mono (URW base 35, shipped with Ghostscript) as TrueType files in
`figures/src/fonts/`. That folder is not in the repository. Any Helvetica-like font gives the same layout.
