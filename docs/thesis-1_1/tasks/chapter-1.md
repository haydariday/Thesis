# Chapter 1 Tasks

Goal: turn `sub/chapter 1/v2/chapter-1.src.md` into a formal thesis introduction of about 2,000 words. The chapter keeps the final-study scope, adds a structure preview, removes every bullet list and follows the language guide in `guide/1 The Language of Chapter 1.pdf`.

Sources: `sub/chapter 1/v2/chapter-1.src.md`, the Introduction of `docs/conference/final-conference/final-conference.tex` and the guide PDF.

Sections: 1.1 Background, 1.2 Problem Statement, 1.3 Research Questions, 1.4 Research Objectives, 1.5 Scope and Limitations, 1.6 Expected Contributions, 1.7 Thesis Structure.

## 0. Before writing

- [x] Read the guide PDF once. Note the three moves, the informal word list, the weak verb list and the academic phrases.
- [x] Read Chapter 1 v2 and the paper's Introduction side by side. List the claims that appear in both, the claims that appear only in v2, and the claims that appear only in the paper.
- [x] Decide whether to edit v2 in place or copy it to `v3/`. The NOTES convention says a frozen version is copied, while a working version is edited. Record the decision in `NOTES.md`.
- [x] Confirm the scope in writing: two research questions, a descriptive persona analysis, C2 and C3 as reference conditions, Wordle only, no expert evaluation.
- [x] Run the baseline build: `python3 ../number_refs.py chapter-1.src.md chapter-1.md`, then `python3 ../../../../../.agents/skills/thesis-writing-style/check_style.py chapter-1.md`. Record the flags that already exist, so new ones stand out.

## 1. Structure and the three moves

- [x] Check 1.1 against Move 1, establishing the territory. It should state why difficulty matters, why manual playtesting is expensive, what automated and LLM playtesters already do, and where the single-playstyle limit appears.
- [x] Check 1.2 against Move 2, establishing the gap. It should use negative evaluative language such as "remains unclear", "few studies" or "has not been tested", and it should name the two conditions for usable difficulty data.
- [x] Check 1.3 to 1.6 against Move 3, occupying the gap. The questions, objectives, scope and contributions should follow from the gap without adding a new claim.
- [x] Add 1.7 Thesis Structure as a short preview of each chapter. The guide marks this move as obligatory, so it stays even though the style checker flags chapter references. Record the exception in the review task below.
- [x] Check the order of the sections against the paper: problem, gap, questions, objectives, scope, contributions, structure.
- [x] Move any method detail that belongs in Chapter 3 out of Chapter 1. Sampling, model settings, prompt anatomy and measures stay in Chapter 3.

## 2. Language and style

- [x] Remove the informal words in the table below.
- [x] Replace weak verbs with academic verbs. For example, "look at" becomes "examine", "talk about" becomes "discuss", "show" becomes "demonstrate" or "indicate", and "do an analysis" becomes "conduct an analysis".
- [x] Fix the verb tense. General claims use the present, earlier research uses the present perfect, and the completed run uses the past.
- [x] Remove every first-person form: "we", "our", "us", "I" and "my". Name the actor or use the passive for process steps.
- [x] Remove ", and" and every em dash.
- [x] Convert the bullet list in 1.3 into two labeled paragraphs, one for RQ1 and one for RQ2.
- [x] Convert the numbered objectives in 1.4 into connected prose. Each objective names the research question it answers.
- [x] Check that every paragraph carries at least one explicit connective, chosen from However, Thus, Moreover, Therefore, By contrast, Consequently or As a result.
- [x] Check for runs of short sentences that read as a list. Merge them with "while", "since", ", which" or "after which".
- [x] Check word repetition, especially "difficulty", "playtester", "LLM" and "persona". Vary the sentence openings and use pronouns only when the referent is clear.
- [x] Check for direct translation from Indonesian. Replace literal phrasing with the academic phrases in the guide.
- [x] Keep each paragraph at four to six sentences. Split anything over 30 words.

| Avoid | Use |
|---|---|
| Nowadays | In recent years |
| A lot of | Many, numerous, a considerable number of |
| Things | Factors, elements, aspects |
| Really | Considerably, substantially |
| In today's world | In recent years |
| I think | This study argues, the evidence indicates |
| look at | examine, investigate |
| talk about | discuss, analyse |
| show | demonstrate, indicate, reveal |
| do an analysis | conduct an analysis |
| kind of, sort of | relatively, moderately |
| get better results | produce better results, yield better results |
| etc. | such as X and Y |

## 3. Content and citations

- [x] Verify every claim against v2 and the paper. Add no new claim that the study does not support.
- [x] Use quoted What ...? questions after an introductory paragraph. The conference paper still uses the older "How consistent" wording.
- [x] Keep the Wordle rationale: short games, deterministic feedback, public per-puzzle human results and prior single-agent work.
- [x] Keep the scope statement: Wordle only, objective difficulty, two research questions, descriptive personas, two reference conditions and no expert evaluation.
- [x] Check every citation key against `references.bib`. Integrate the citation at the end of the claim it supports.
- [x] Keep the Engaging Data footnote. The title and URL are checked; the access date is still pending.
- [x] Check that the chapter does not reveal the answer word, the guess limit or human scores as prompt material. Those are method details, not introduction material.

## 4. Build and review

- [x] Run `python3 ../number_refs.py chapter-1.src.md chapter-1.md` from the version folder.
- [x] Run `python3 ../../../../../.agents/skills/thesis-writing-style/check_style.py chapter-1.md`. Fix every flag except the chapter references in 1.7, and record that exception in `NOTES.md`.
- [x] Read the chapter once for rhythm and connectives. The checker cannot judge flow.
- [x] Compare the chapter with the paper's Introduction. Every paper claim should appear, and no emphasis should change.
- [x] Record the word count and the changes in `NOTES.md`.
- [x] Build the LaTeX PDF: `pdflatex chapter-1.tex`, `biber chapter-1`, then `pdflatex chapter-1.tex` twice; output `v3/chapter-1.pdf`.
- [ ] Commit with the message `T1: Expand Chapter 1`.

## Definition of done

- The chapter is 1,900 to 2,100 words and has sections 1.1 to 1.7.
- The chapter carries no bullet lists, no first person, no ", and" and no em dashes.
- Every paragraph has an explicit connective and four to six sentences.
- The three moves are present: territory in 1.1, gap in 1.2, occupation in 1.3 to 1.6, and structure in 1.7.
- Every claim is cited, and every citation key exists in `references.bib`.
- The style checker reports no flag except the recorded 1.7 exception.
- `chapter-1.md` is rebuilt and the chapter is ready for `thesis.tex`.
