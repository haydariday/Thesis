# Chapter 2 – working notes

Structure: 2.1 Automated Game Playtesting (2.1.1 to 2.1.3), 2.2 Game Difficulty and Engagement, 2.3 Personas for Player Diversity (2.3.1 and 2.3.2), 2.4 Multi-Agent Debate and 2.5 Research Gap and Positioning (2.5.1 to 2.5.3).

## Versions

Same layout as Chapter 1: one folder per version, frozen once sent to a supervisor. The tools are shared from `../chapter 1/`.

| Version | Date | Status | Notes |
|---|---|---|---|
| v1 | 2026-10-15 | frozen | First draft, aligned with the proposal's Reference Tracing (1.1 Difficulty and Its Impacts, 1.2 Automatic Playtesting) and the supervisors' comments. 23 references from the pool in `../chapter 1/number_refs.py`: 14 of Chapter 1's, the 7 spare entries, plus the proposal's Guzsvinecz and Klepek (Dark Souls). |
| v2 | 2026-10-15 | superseded by v3 | v1 paraphrased into the proposal's voice ("classical yet highly powerful", "also noteworthy", "LLMs can indeed be employed", "there are two types of difficulty", "operationalized through the guess count", "To accommodate this gap"). Same structure, content and 24 references; first person "we" for the debate choice and positioning. |
| v3 | 2026-12-13 | working | Full-thesis rewrite in 4,028 words and 30 references. The former 2.3 Related Work is split into 2.3 Personas for Player Diversity and 2.4 Multi-Agent Debate, and 2.5 Research Gap and Positioning closes the chapter. Adds Tables 2.1 and 2.2. Applies `../../guide/Chapter 2.docx`: definition-oriented and comparative prose, reporting verbs, no bullet lists and explicit connectives. The style checker reports zero issues. The full thesis build now includes Chapter 2. |


## v3 language pass (2026-12-13)

- Guide: `../../guide/Chapter 2.docx`.
- The chapter is definition-oriented: it defines playtesting, objective difficulty, personas and debate before comparing the studies.
- It compares and evaluates the studies rather than listing them, and uses reporting verbs such as demonstrate, report, argue, propose and find.
- No bullet lists, no first person, no comma-and constructions and no em dashes. The style checker reports zero issues.
- Source: 4,028 words and 30 references. The build is `python3 "../../chapter 1/number_refs.py" chapter-2.src.md chapter-2.md`.
- The chapter stays generic except for the requested study positions in 2.1.3, 2.2, 2.3.1 and 2.3.2 and the two sentences in 2.4 that state which debate arrangement and consensus this study uses and why. It does not name "the playtester", the bridge, the conditions or the Chapter 3 design.
- Scoped the single-agent limitation to the reviewed LLM playtesters that measure difficulty and acknowledged MIMIC as a persona-based tester for coverage.
- Moved persona drift from 2.3.3 to 2.4 and removed the duplicate behavioral-check paragraph. 2.3 now covers personas and persona prompting; 2.4 covers debate types, consensus, the conditional benefit, persona drift and game competence.
- Added the 2026 mapping study by Varalta et al. to 2.3.1. It covers 24 persona-based playtesting publications, reports heterogeneous methods and notes limited external validity.
- Opener updated on 2026-12-16: two sentences link back to the introduction's problem (costly manual playtesting, consistency across runs and agreement with human difficulty as the criteria for usable difficulty data) without naming Chapter 1.

## Build

From inside the version folder:
`python3 "../../chapter 1/number_refs.py" chapter-2.src.md chapter-2.md`

Numbering restarts at [1] in this chapter. When the chapters are merged into one paper, build the merged source once so that the numbers run across the whole paper.

## Alignment with the proposal

| Proposal | Chapter 2 |
|---|---|
| 1.1 fun and accomplishment, Dark Souls, souls-like [2], [14], [15] | 2.2 P1 |
| 1.1 Constant: subjective (skill, stress, emotion) vs objective | 2.2 P2 |
| 1.2 APLib goal structures and DSLs, programming effort (credited to Prasetya, not Alvarado Villa) | 2.1 P2 |
| 1.2 Francillette: deterministic, platformer only, complex setup | 2.1 P2 |
| 1.2 Xiao: worse play, human-like difficulty patterns, handicap system | 2.1 P4 |
| 1.2 Zhao: match-3, numerical board, code coverage and bugs | 2.1 P4 |
| 1.2 Bateni: long-term planning, adapts to rule changes | 2.1 P4 |
| Background: Delfosse, no natural human behavior | 2.1 P3 |
| Background: "automated consensus frameworks remain absent" | 2.4 P2 |
| 3.2 Liang "tit for tat" with a managing agent | 2.3 P3 |
| 5 guess count proxy, 3.2 vs 5.8 example, no demographics; RQ1 SD; RQ2 correlation | 2.2 P4–P5 |
| Supervisor II: why debate | 2.3 P4 |
| Supervisor II: random sample, population not individuals | 2.2 P5 |

RQ3 (persona behavior) added on 2026-10-15: MIMIC in 2.3 P2, Baltaji in 2.3 P3, and a third open question in 2.4.

Table 2.1 (related-study comparison) removed on 2026-10-15 as redundant with 2.3–2.4.

Left out on purpose (outside the conference scope): Slay the Spire as a case study, the single-agent comparison, the token-ratio cost, and the expert evaluation (RQ3).

## TODO: verify before submitting

1. Each claim about a cited paper against the paper itself, especially these:
   - ChatEval [chan2024]: that role diversity matters to its results.
   - Guzsvinecz [guzsvinecz2024]: the book editors (copied from the proposal, where they match the authors).
2. Klepek [klepek2017] is a Vice magazine article. A conference reviewer may want a scholarly source for the souls-like sub-genre.
3. 2.3 P4 justifies Liang-style debate (a managing agent, opposing positions). Check that it matches the protocol described in Chapter 3. Pilot-02 uses playstyle advisors (Bold, Cautious, Casual) under a GM, not the Negative/Positive pair in the proposal.
4. Done 2026-12-13: `../chapter 1/references.bib` now has 31 entries and covers all 29 Chapter 2 citations. Add future keys to both that file and `number_refs.py`.
5. "LLM outputs vary between calls" (2.4, and 1.2 in Chapter 1) still has no source.
