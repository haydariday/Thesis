# Thesis Tasks

One file per chapter, plus one for the build and one for the appendices. Each task is a checkbox with an acceptance check, so a task is done only when the check passes.

Work order: Chapter 1 first, then the build skeleton, then Chapters 2 to 6, the abstract and the appendices.

## Status

| File | Scope | Status |
|---|---|---|
| `chapter-1.md` | Introduction | draft v3 done, review pending |
| `chapter-2.md` | Literature Review | draft v3 done, review pending |
| `chapter-3.md` | Research Methodology | v2 with 3.1 overview, Cautious quote, Appendix A prompts and guide pass in thesis, revision pending |
| `chapter-4.md` | Results | draft v1 added, review pending |
| `chapter-5.md` | Discussion | not created yet |
| `chapter-6.md` | Conclusion | not created yet |
| `appendices.md` | Appendices A to E | not created yet |
| `build.md` | `build_thesis.py`, `thesis.tex`, `thesis.pdf` | Chapters 1 to 3 and Appendix A built |
| `placement-map.md` | Where the prompts and the method sit | reference |
| `proofread.md` | Source of truth and rebuild rules for proofreading | ready |

## Conventions

1. The thesis body carries no bullet points. Research questions, objectives, measures and findings are written as paragraphs. Task files and the plan may use lists.
2. Every paragraph carries at least one explicit connective between its sentences, such as However, Thus, Moreover, Therefore, By contrast, Consequently or As a result.
3. Every number is copied from `experiments/final-analysis/metrics.json` or one of its CSVs, never recomputed by hand.
4. Every new or edited chapter file runs through `.agents/skills/thesis-writing-style/check_style.py`, and every remaining flag is either fixed or recorded with a reason.
5. Each chapter keeps a `NOTES.md` row for the version, the date and the change.
6. A task is not done until the chapter builds in `thesis.tex` or the file passes its own check.
7. No bootstrap. The final study reports values and p-values, with F-distribution intervals for the ICCs and rank tests for the contrasts. The pilot's bootstrap intervals are not used.

## Chapter 1 focus

Chapter 1 has its own guide in `../guide/1 The Language of Chapter 1.pdf`. The task file applies that guide: formal vocabulary, strong academic verbs, the three moves of an introduction and a closing structure preview. The structure preview refers to chapters by number, which the style checker flags. That exception is recorded in the chapter 1 task list.
