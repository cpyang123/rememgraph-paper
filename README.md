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
- Table 1, Graphiti on SWE-ContextBench is filled in, with a footnote: its search failed on 5 of 107 tasks
  (a lone underscore in the task text). The search call is fixed since 2026-12-18 and the three runs are
  queued again (job 2255977). When they finish, replace the cell and drop the footnote and the sentences
  on the fault in Appendix A.
- ChainSWE with only the agent's changes carried over between bugs. Our runner also keeps the reference
  tests of graded bugs (Section 4.5 and Limitations). The headline is provisional until this rerun. The
  runner switch for it exists since 2026-12-18 (`benchmark.reference_tests=drop`); the runs are not
  submitted yet.
- The last two columns of Table 2 were measured on the version without own evidence, which took task
  outcomes from the grader. Repeat them on the full method, or keep the disclosure in Appendix C.1.
- A second agent model with the full method, and chains that played no part in the design.

Text to complete:

- AI use statement: the authors must confirm that it describes their use of AI tools. It is required,
  like the impact statement, and both sit before the references, outside the page limit. The official
  example paper titles it "AI Use Statement"; the author instructions call it AI disclosure statement.
- Link to the anonymized code (Appendix A).
- `wu2025thinking` is cited as a preprint. It has a NeurIPS 2025 listing that may be a workshop version.

## Before submission

- [ ] Compile with the official style, clear every error and warning, and check the eight-page limit.
- [ ] Abstract: one paragraph of six sentences and about 230 words. The official example paper asks
      for roughly 4 to 6 sentences.
- [ ] Figures: all text is 10 pt at printed size, no Type 3 fonts are embedded, no text sits on a grey
      background and no graphic carries a title (rules of the official example paper). Check again after
      any change to a figure.
- [ ] Citations with several keys are in order of year.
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
