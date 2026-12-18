# Thesis Build Tasks

Goal: assemble the full thesis from the chapter sources into one `thesis.tex` and `thesis.pdf`.

## Current scaffold

- [x] `build_thesis.py` reads chapter `.src.md` files and strips the chapter and section numbers.
- [x] `thesis.tex` has the title page, table of contents, Chapters 1, 2 and 3, and the References chapter.
- [x] `thesis.pdf` builds with pdfLaTeX and biber.
- [x] The title page uses the thesis title, author, programme, e-mail and December 2026.
- [x] Chapter 2 is in `CHAPTERS` and in the full build.
- [x] Chapter 3 v2 is in `CHAPTERS` and in the full build; its figures resolve through the graphics path.
- [ ] Add Chapters 4 to 6 to `CHAPTERS` when their sources exist.
- [ ] Add the abstract, list of figures, list of tables and abbreviations.
- [x] Appendix A (agent prompts) is in the build; Appendices B to E are pending.
- [ ] Add the chapter figures and the result figures to the build.
- [ ] Build the Word version with Zotero citations.

## Build

From anywhere:

```bash
python3 docs/thesis-1_1/build_thesis.py
```

The script writes `thesis.tex`, compiles it in `build/` and copies `thesis.pdf` to `docs/thesis-1_1/thesis.pdf`. Use `--tex-only` to regenerate the TeX without compiling.

## Notes

- `references.bib` in `docs/thesis-1_1/` is the thesis-wide bibliography, copied from the conference paper.
- The ToC only lists the chapters that are present. It grows as chapters are added.
- The References chapter starts on a new page, so the end of Chapter 1 may leave a mostly blank page until later chapters fill it.
