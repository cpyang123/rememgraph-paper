# Remember the Work, Not Just the Lesson

Draft of the ReMemGraph paper for ICML 2027 (abstract January 14, paper January 22).

## Open it in Overleaf

1. New Project, then Import from GitHub (or Upload Project with a zip of this folder).
2. Compile `main.tex` with pdfLaTeX.

The official ICML 2027 style files are in the project, next to `main.tex`: `icml2027.sty`, `icml2027.bst`,
`fancyhdr.sty`, `algorithm.sty` and `algorithmic.sty`, unchanged from
`https://media.icml.cc/Conferences/ICML2027/styles/icml2027.zip` as downloaded on 2026-12-18. If they are
ever missing, `preamble/standin.tex` gives a plain two-column layout with a red notice, so the project still
compiles; page count and fonts are only right with the official files.

**Compiled on 2026-12-18 with the official style: no errors, 14 pages.** The main text ends in the left
column of page 8 (limit: 8 pages), followed on the same page by the two statements and the start of the
references; the appendix starts on page 11. The build used Tectonic (a XeTeX engine), not pdfLaTeX, so line
and page breaks can differ slightly on Overleaf: check the page count there. The pages have not been looked
at by eye yet (no PDF viewer where it was built). Warnings left: two from `hyperref` about the line break
in the title and an empty anchor, both from the style's title block, and underfull boxes.

## Layout

```
main.tex                 ties everything together
outline.tex              the outline, word for word; compiles on its own, not part of the paper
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

- Table 1, rows marked as older ("None, highest effort", MemOp, Mem0): the cells for SWE-Bench-CL and
  SWE-ContextBench come from runs that predate the repair of malformed replies (runs `*_sealed_s17` to `s19`).
  Their changes are paired with no memory run the same way, not with the first row.
  - Highest effort: matching runs are queued (jobs 2222237 and 2222238); the ChainSWE cell comes with the
    rerun below (job 2320378). Then update Section 4.3 as well.
  - MemOp and Mem0: nothing is queued. Their ChainSWE cells need new runs, because the stored ones predate the
    correction of the handover. A new Mem0 run should not be told the grader's verdict.
- Table 1, Graphiti on SWE-ContextBench is filled in, with a footnote: its search failed on 5 of 107 tasks
  (a lone underscore in the task text). The search call is fixed since 2026-12-18 and the three runs are
  queued again (job 2255977). When they finish, replace the cell and drop the footnote and the sentences
  on the fault in Appendix A.
- ChainSWE with only the agent's changes carried over between bugs. Our runner also keeps the reference
  tests of graded bugs (Section 4.5 and Limitations). The headline is provisional until this rerun. The
  rerun is queued since 2026-12-22 (job 2320378: no memory, highest effort, CoReMem, and our method, seeds
  17 to 19). It leaves out MemOp, Mem0, A-MEM, and Graphiti, so these rows would still come from the old
  runner or stay empty.
- The last two columns of Table 2 were measured on the version without own evidence, which took task
  outcomes from the grader. Repeat them on the full method, or keep the disclosure in Appendix C.1.
- DeepSeek V4 Flash on SWE-ContextBench (job 2201946). ChainSWE and SWE-Bench-CL are in (Appendix C.2):
  no measurable gain, and the abstract, Section 4.2, and the limitations say so.
- Chains that played no part in the design. Nothing is queued.

Text to complete:

- AI use statement: the authors must confirm that it describes their use of AI tools. It is required,
  like the impact statement, and both sit before the references, outside the page limit. The official
  example paper titles it "AI Use Statement"; the author instructions call it AI disclosure statement.
- Link to the anonymized code (Appendix A).

## Before submission

- [x] Compile with the official style, clear every error, and check the eight-page limit (2026-12-18, Tectonic).
- [ ] Compile with pdfLaTeX on Overleaf, check the eight-page limit again, and look at every page.
- [ ] Abstract: one paragraph of six sentences and about 230 words. The official example paper asks
      for roughly 4 to 6 sentences.
- [ ] Figures: all text is 10 pt at printed size, no Type 3 fonts are embedded, no text sits on a grey
      background and no graphic carries a title (rules of the official example paper). Check again after
      any change to a figure.
- [ ] Citations with several keys are in order of year.
- [ ] Read the reviews a critical reader would write and answer them in the text.
- [ ] Every author reads every part, the notation above all.
- [ ] Bibliography: capitalization of titles and venues, published versions of preprints.
- [ ] Remove `outline.tex` from what is submitted.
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
