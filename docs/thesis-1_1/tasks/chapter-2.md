# Chapter 2 Tasks

Goal: turn the 1,761-word v2 into the literature review of the full thesis, following `guide/Chapter 2.docx`.

Source: `sub/chapter 2/v2/chapter-2.src.md`.
Output: `sub/chapter 2/v3/chapter-2.src.md`, `chapter-2.md`, and the full thesis build.

## Work

- [x] Read `guide/Chapter 2.docx`: formal, definition-oriented, comparative and objective prose.
- [x] Read the v2 source, the chapter notes and the conference paper's Related Work.
- [x] Copy v2 to v3 and record the version in `NOTES.md`.
- [x] Keep 2.1 and 2.2, then split the former 2.3 Related Work into 2.3 Personas for Player Diversity and 2.4 Multi-Agent Debate.
- [x] Add 2.5 Research Gap and Positioning with three subsections.
- [x] Expand each cited study with what it did, what it found and what it leaves open.
- [x] Add Table 2.1, the comparison of automated playtesting approaches.
- [x] Add Table 2.2, the comparison of LLM playtesters and debate studies.
- [x] Keep the prose formal and impersonal, with reporting verbs and explicit connectives.
- [x] Remove bullet lists, first person, comma-and constructions and em dashes.
- [x] Keep the chapter generic except for the requested study positions in 2.1.3, 2.2, 2.3.1 and 2.3.2 and the two what/why sentences in 2.4: no "the playtester", no bridge or condition details and no Chapter 3 roadmap.
- [x] Move persona drift to 2.4: 2.3 covers personas and prompting; 2.4 covers types, consensus, the conditional benefit, drift and game competence.
- [x] Check every citation key against the shared bibliography.
- [x] Build `chapter-2.md` with `number_refs.py` and run the style checker.
- [x] Add the chapter to `CHAPTERS` in `build_thesis.py` and rebuild the full thesis.
- [ ] Commit the chapter.

## Definition of done

- The chapter has sections 2.1 to 2.5 with 8 subsections.
- The source is 4,028 words with 30 references.
- Both comparison tables are present.
- The style checker reports zero issues.
- The full thesis PDF includes Chapter 2 after Chapter 1.
