# Proofreading Handoff

Another agent may proofread or edit the thesis. This file records what is editable and what is generated, so a change can be merged without losing work.

## Source of truth

- Chapter 1 text: `sub/chapter 1/v3/chapter-1.src.md`
- Chapter 2 text: `sub/chapter 2/v3/chapter-2.src.md`
- Chapter 1 bibliography: `sub/chapter 1/references.bib`
- Thesis-wide bibliography: `references.bib`
- Build script: `build_thesis.py`
- Version records: `sub/chapter 1/NOTES.md` and `sub/chapter 2/NOTES.md`

## Generated files, do not edit

- `sub/chapter 1/v3/chapter-1.md`
- `sub/chapter 1/v3/chapter-1.tex`
- `sub/chapter 1/v3/chapter-1.pdf`
- `sub/chapter 2/v3/chapter-2.md`
- `thesis.tex`
- `thesis.pdf`
- `build/`

A direct edit to a generated file is overwritten by the next build. If a change is easier to make in the `.tex`, port it back to `chapter-1.src.md` first.

## Rebuild after a text change

From the version folder:

```bash
cd "docs/thesis-1_1/sub/chapter 1/v3"
python3 ../number_refs.py chapter-1.src.md chapter-1.md
python3 ../../../../../.agents/skills/thesis-writing-style/check_style.py chapter-1.md

cd "docs/thesis-1_1/sub/chapter 2/v3"
python3 "../../chapter 1/number_refs.py" chapter-2.src.md chapter-2.md
python3 ../../../../../.agents/skills/thesis-writing-style/check_style.py chapter-2.md
```

Then rebuild the full thesis:

```bash
python3 docs/thesis-1_1/build_thesis.py
```

The full build rewrites `thesis.tex` and `thesis.pdf`. The standalone `chapter-1.tex` and `chapter-1.pdf` need the same source and are optional.

## Current conventions

- RQ1 and RQ2 are quoted questions that start with What.
- Section 1.3 opens with an introductory paragraph that separates reliability from validity.
- No bullet lists, no first person, no comma-and constructions and no em dashes.
- The six chapter references in 1.7 are the only accepted style-check flags, since the language guide requires the structure preview.
- Chapter 1 is 1,981 words with 19 references.
- Chapter 2 is 4,028 words with 30 references and passes the style checker with zero issues. It stays generic except for the requested study positions in 2.1.3, 2.2, 2.3.1 and 2.3.2 and the two what/why sentences in 2.4; system terms and the rest of the method belong to Chapter 3.

## If a new version is created

Copy `v3` to `v4`, make the edits there and add a row to `NOTES.md`. Then change the `CHAPTERS` entry in `build_thesis.py` from `v3` to `v4` before rebuilding.
