# Chapter 1 – working notes

Working title: **Persona-Based Multi-Agent LLM Debate as an Automated Playtester: Validating Game Difficulty Data Against Human Performance Baselines**
Scope: conference scope (Wordle only, RQ1 consistency, RQ2 human difficulty alignment). This follows the repo roadmap. The single-agent condition and the debate without personas enter the final study as reference conditions, reported as context. Slay the Spire and expert evaluation are out of scope.

## Versions

Each version lives in its own folder (`v1/`, `v2/`, …) with `chapter-1.src.md`, `chapter-1.md` and, once built, `chapter-1.docx`. The tools (`number_refs.py`, `references.bib`, `build_docx.sh`, `zotero.lua`) are shared at this level. A version is frozen once it is sent to a supervisor. Later edits go into a new folder copied from the latest one.

| Version | Date | Status | Structure and changes |
|---|---|---|---|
| v1 | 2026-10-13 | frozen | 1.1 Background, 1.2 Problem Identification, 1.3 Objective. Includes the 2026-10-15 hand edits to `chapter-1.md` (Weber cited on the opening question, hypotheses removed), now also applied to `chapter-1.src.md`. |
| v2 | 2026-10-15 | superseded by v3 | Six subheadings: 1.1 Background, 1.2 Problem Statement, 1.3 Research Questions, 1.4 Research Objectives, 1.5 Scope and Limitations, 1.6 Expected Contributions. The single-agent scope sentence and the contribution sentence moved from Background P4 to 1.5 and 1.6. Objectives 2 and 3 now name the RQ they answer. 1.5 is new text, kept general (Wordle only, objective difficulty, system validation, no single-agent comparison, group-level human baselines); the technical details (sampling by category, fixed configuration, public feedback only, loss = 7) belong in chapters 2–3. RQ3 (persona behavior, descriptive; measured by `persona_stats.py` from P13) and objective 4 added on 2026-10-15, citing Baltaji et al. (persona conformity) and Xiao and Yang's unreported variance. Needs supervisor approval as a scope change. `docs/experiments/pilot-02-plan.md` still says every measurement sits under RQ1 or RQ2. On 2026-11-11 RQ3 was removed and the persona behavior is described in 1.3 without a numbered question, so the chapter keeps the RQ1–RQ2 conference scope. 1.5 now reports the single-agent and no-persona conditions as reference conditions, and 1.6 gained a fifth contribution. RQ3 stays in the thesis report as the expert evaluation. |
| v3 | 2026-12-13 | working | Full-thesis rewrite in 1,981 words and 19 references. Sections 1.1 to 1.7: three-move introduction (territory in 1.1, gap in 1.2, occupation in 1.3 to 1.7), RQ1 and RQ2 as quoted What questions after an introductory paragraph, objectives as connected prose and a new 1.7 thesis structure preview. Applies `../../guide/1 The Language of Chapter 1.pdf`: formal vocabulary, strong verbs, no bullet lists and explicit connectives. The style checker reports zero issues except six chapter cross-references in 1.7, which the guide marks obligatory; this row records that exception. |


## v3 language pass (2026-12-13)

- Guide: `../../guide/1 The Language of Chapter 1.pdf`.
- Move 1 (territory) is 1.1, Move 2 (gap) is 1.2 and Move 3 (occupation) is 1.3 to 1.7.
- No bullet lists. RQ1 and RQ2 are quoted What questions after an introductory paragraph; the four objectives are connected prose.
- The style checker reports zero issues except six chapter references in 1.7. The guide requires the structure preview, so the exception is intentional.
- Source: 1,981 words and 19 references. The build is `python3 ../number_refs.py chapter-1.src.md chapter-1.md`.


## PDF build (v3)

- `chapter-1.tex` is generated from `chapter-1.src.md` with pandoc (`--biblatex`) and wrapped in the thesis preamble.
- Build from `v3/`: `pdflatex chapter-1.tex`, `biber chapter-1`, then `pdflatex chapter-1.tex` twice.
- The PDF is 6 pages and uses `../references.bib`. The bibliography starts as a section after 1.7, so the chapter runs to page 6.

## Files (per version)

- `vN/chapter-1.md`: final text with IEEE numbers (paste into Word).
- `vN/chapter-1.src.md`: the source with citation keys such as `[@xiao2025]`. Edit this file, then rebuild from inside the version folder:
  `python3 ../number_refs.py chapter-1.src.md chapter-1.md`
  `number_refs.py` also holds unused entries (Bateni, Chan, Holmgård, Gudmundsson, Smit, StS dataset) for later chapters.
- New version: `cp -r v3 v4`, then add a row to the table above.

## Word / OnlyOffice export (live Zotero citations)

- `references.bib`: the shared chapter bibliography now holds 33 entries after the Chapter 2, Varalta and Koo keys were added. It covers the 19 Chapter 1 citations, the 30 Chapter 2 citations and the Engaging Data footnote entry. Import it into Zotero (with Better BibTeX) via File > Import, into the collection `Thesis – Chapter 1`.
- `./build_docx.sh [vN]` builds `vN/chapter-1.docx` (default: the highest version) with pandoc and `zotero.lua` (BBT's filter). Zotero must be running.
- In OnlyOffice (Plugins > Zotero, desktop mode) or Word (Zotero tab), choose IEEE, then Refresh. Then put the cursor under "References" and use Insert/Add Bibliography, because zotero.lua only inserts the bibliography for .odt output.
- If you add a citation: add it to Zotero, keep its Citation Key equal to the `[@key]` in the source, then rebuild.

## Structure (v1): 1.1 Background, 1.2 Problem Identification, 1.3 Objective

| Background paragraph | Role | Rubric criteria |
|---|---|---|
| P1 | Difficulty, manual playtesting cost, need for cheap human-like difficulty evidence | 1, 2 |
| P2 | Existing approaches, single-agent LLM gap, specific problem | 1, 2, 4 |
| P3 | "To accommodate this gap, we establish...", key terms, consensus on actions (protocol details deferred to the method chapter, where Supervisor I's consensus question must be answered) | 2, 6 |
| P4 | Why Wordle, method overview, scope limits, contribution | 6, 7, 8 |

## Changes from the proposal

- Reframed from "difficulty assessment" to "automated playtester that produces difficulty data".
- Background, paragraph 2: the proposal put deep learning next to [5], but Prasetya et al. (APLib) uses programmed agents. Deep RL is now cited to Delfosse et al.
- The proposal's Background credited APLib to "Alvarado Villa et al.", which was wrong; it is now credited to Prasetya et al.
- RQs, objectives, and hypotheses were rewritten for the conference scope. H2 uses the majority-class baseline, as in `experiments/pilot-01/metrics.json`.
- Reference list converted from the Indonesian Mendeley locale to English IEEE.

## TODO: verify before submitting

1. [8] Delfosse et al.: add the arXiv ID.
2. Engaging Data: from v2 on it is a footnote, not a bibliography entry (a website, not a publication). v3 keeps the title and URL. The access date is still missing.
3. The scope change (thesis scope narrowed to the conference scope) still needs the supervisors' approval.

## Deferred to the method chapter

- Why debate (Supervisor II): the debate-justification paragraph (Liang et al., Du et al.) was removed from Chapter 1 for flow. Its citation entries remain in `number_refs.py` for reuse.
