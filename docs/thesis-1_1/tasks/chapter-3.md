# Chapter 3 Tasks

Goal: revise the Chapter 3 v2 source into the method chapter described in `OUTLINE.md` and keep it in the full thesis build.

Current: `sub/chapter 3/v2/chapter-3.src.md` is in `CHAPTERS` and in `thesis.pdf`. The v2 already covers the design, conditions, measures and analysis. The revision adds the overview, implementation detail, prompt and run evidence.

## Revision

- [x] Add 3.1 Overview of the Study with the whole-study figure.
- [x] Reorder the design sections so the architecture, personas, bridge and debate follow the overview.
- [ ] Add 3.2.4 Implementation and Logging: LangGraph topology, parsing, validation, repairs, checkpoints and the call record.
- [x] Show the exact Cautious instruction in 3.2.1; the full prompt set is in Appendix A.
- [x] Move the zero-shot explanation from 3.2.3 to 3.2.2.
- [x] Apply the Chapter 3 guide: past and passive procedure, present definitions, explicit justifications and the issues paragraph.
- [x] Add Figure 3.4: visual of the two debate rounds behind RESIN, with each agent's word, reason and decision.
- [ ] Add Figure 3.5: opening and closing turns of one run record, with the middle cut.
- [ ] Add Figure 3.6: human difficulty distribution and the tercile cut-points.
- [ ] Add the frozen configuration and sample composition tables.
- [ ] Add the provenance section for the archive, run and analysis artifacts.
- [x] Add Appendix B: CLI log of the example game, opening round, middle cut and final decision.
- [x] Replace the old pipeline figure with the new study flow.
- [x] Run the style checker and rebuild the full thesis.

## Definition of done

- The revised Chapter 3 is in `CHAPTERS` and the full thesis builds.
- The six planned figures are present and numbered consistently.
- The prompt listing and run excerpt are real artifacts.
- The style checker reports zero issues.
