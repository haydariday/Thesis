# Full Thesis: Table of Contents and Writing Plan

Status: proposal for review, 13 December 2026.

This file plans the full thesis version of `docs/conference/final-conference/final-conference.tex` inside `docs/thesis-1_1/`. The study, the numbers and the argument stay the same. The layout changes to a generic thesis report: numbered chapters, one bibliography, appendices and much more methodological and result detail than the eight pages of the conference paper allow.

The existing Chapter 1 to 3 sources (v2) already describe the final study, not the pilot. They are reused, expanded and reformatted. Chapters 4 to 6, the abstract and Appendices B to E are new. Task files live in `tasks/`; `tasks/placement-map.md` maps the full prompting and the whole method.

## Evaluator feedback built into the plan

The evaluator raised three points. The underlined phrases are the requirements; the plan marks where each one is answered.

1. <u>Show the exact prompts and the persona text.</u> Chapter 3 shows the evidence next to the method: the persona text sits in 3.2.1, the request structure is explained in 3.2.2, and the run record sits in 3.2.4 as Figure 3.5, with its call record in Table E.1. Appendix A reproduces every system message word for word, while Appendix B keeps the CLI log of the example game, so the chapter can be read without the appendices and the appendices remain complete.
2. <u>No bullet points in the thesis body.</u> Research questions, objectives, measures and findings are written as paragraphs. Only the table of contents, the lists of figures and tables, and the tables keep list formatting. The Chapter 1 bullet lists are converted when the chapter is expanded. The lists in this plan are navigation only.
3. <u>Explicit connectives between sentences (kata penghubung).</u> Every paragraph carries at least one explicit link between its sentences, chosen from However, Thus, Moreover, Therefore, By contrast, Consequently and As a result. A dedicated pass removes paragraphs whose sentences sit side by side without a link, and it rewrites runs of short sentences that read as a list.

## 1. Format and build

| Item | Decision |
|---|---|
| Document class | LaTeX `report`, A4, 12 pt, 2.5 cm margins, one-and-a-half line spacing, Times (`mathptmx`), uppercase chapter headings |
| Citations | IEEE numeric through `biblatex` and `biber`, one reference list at the end (`references.bib`, 36 entries) |
| Source files | Markdown chapter sources with `[@key]` citations, as in the current chapters, so prose can be edited without LaTeX |
| Assembled output | `thesis.tex` and `thesis.pdf`, built by a new `build_thesis.py` (adapted from `docs/conference/build_paper.py`) |
| Secondary output | Optional `thesis.docx`, either through pandoc with static IEEE citations or through the existing Zotero pipeline |
| Front matter | Title page, abstract, table of contents, list of figures, list of tables, list of abbreviations |
| Body length | About 28,000 words including appendices, against 4,800 words in the conference paper |
| Figures | 2 existing TikZ figures, 3 new method figures and 6 new result figures, plus 1 prompt listing |
| Icon figure | Figure 3.1 uses Material Symbols (Apache 2.0) and compiles with xelatex; the thesis body stays on pdflatex |
| Tables | 3 existing tables, 3 new method tables, 2 literature tables, 11 result tables, 1 discussion table and 1 appendix table |
| Prose conventions | No bullet lists in the thesis body, and at least one explicit connective in every paragraph |

The build reuses the preamble of `template/Template.tex`. The chapter files keep the current workflow: edit `chapter-N.src.md`, number the references where a static document is needed, then let the build script assemble the LaTeX. The `{{REFERENCES}}` placeholders and per-chapter reference lists are dropped, because the thesis has one bibliography at the end.

## 2. Where the conference paper content goes

Every section of the paper has a home in the thesis. The last column names the extra material that the thesis adds.

| Conference paper | Thesis | Added detail |
|---|---|---|
| Abstract | Abstract | design numbers, all three conditions, cost |
| I. Introduction | 1.1 to 1.6 | thesis structure (1.7), reference-condition framing |
| II-A. Automated playtesting | 2.1 | comparison table of playtesting families |
| II-B. Difficulty and behavioral measures | 2.2 | formal definitions of consistency and agreement |
| II-C. Personas and multi-agent debate | 2.3 and 2.4 | persona evidence, debate evidence and their limits in separate sections |
| Study overview | 3.1 | the three stages and the whole-study figure |
| III-A. The playtester | 3.2 | implementation, logging, message anatomy |
| III-B. Debate protocol | 3.2.3 | full turn example, repair path, call budget |
| III-C. Experimental configuration | 3.3 and 3.4 | data cleaning, sample composition, frozen configuration, run record |
| IV. Results (overview, RQ1, RQ2, behavior, cost) | 4.1 to 4.7 | confidence intervals, confusion matrices, distribution tests, sensitivity checks |
| V. Discussion and threats | 5.1 to 5.7 | mechanism, prior-work comparison, four validity categories |
| VI. Conclusion | 6.1 to 6.5 | contributions, limitations, future work |
| Tables I to III | 3.2, 4.2 and 4.11 | full versions of each table |
| Figures 1 and 2 | 3.2 and 3.1 | architecture reused, pipeline replaced by the whole-study figure |
| References | References | same 36 entries |

## 3. Table of contents

Word counts are targets for the body text, not counting tables, captions and references.

### Front matter

- **Title page.** Title, author, programme, e-mail, date.
- **Abstract** (about 350 words). Problem, system, three conditions, 3,000 games, RQ1 and RQ2 results, persona finding, cost trade-off, contribution.
- **Table of Contents.**
- **List of Figures.**
- **List of Tables.**
- **List of Abbreviations.** GM, LLM, RQ, ICC, SD, MAE, QWK, CI, T1 to T3, D1 to D4, C1 to C3, W1.

### Chapter 1 Introduction (about 2,100 words)

1.1 Background. Difficulty as a design question, the cost of manual playtesting, automated and LLM playtesters, the single-playstyle gap and Wordle as the case study.
1.2 Problem Statement. Why consistency across runs and agreement with human difficulty are the two conditions for usable difficulty data, and why persona behaviour matters.
1.3 Research Questions. An introductory paragraph separates reliability from validity. RQ1 (consistency across repeated runs) and RQ2 (agreement with human difficulty) are then written as <u>quoted What-questions in labeled paragraphs rather than bullet points</u>. The persona analysis stays descriptive, as in the conference scope and Chapter 1 v2.
1.4 Research Objectives. The four objectives are stated in <u>connected prose, not a numbered list</u>, and each one names the research question it answers.
1.5 Scope and Limitations. Wordle only, objective difficulty, system validation, two reference conditions, group-level human baseline, no expert evaluation.
1.6 Expected Contributions. The playtester, the consistency evidence, the agreement evidence, the persona description and the two reference conditions.
1.7 Thesis Structure (new). One short paragraph per chapter, as the language guide requires. The chapter references are a recorded exception to the no-cross-reference rule.

### Chapter 2 Literature Review (about 4,000 words)

The v3 chapter is 4,028 words with 30 references. It splits the former related-work section into personas and debate. It also adds two comparison tables and more detail per cited study.

2.1 Automated Game Playtesting
2.1.1 Manual playtesting and its cost. What playtesting observes, why sessions and repetition make it expensive.
2.1.2 Hand-crafted and learning-based playtesters. APLib, mathematical difficulty models, learned difficulty prediction, deep reinforcement learning. What each requires and what it cannot transfer.
2.1.3 LLM-based playtesters. Zhao and Tang, Bateni and Whitehead, Xiao and Yang. Why a text description of the rules removes per-game engineering, where the single-agent limit appears, why multi-agent LLM systems have not been applied to difficulty, and the multi-agent route this study takes.
2.2 Game Difficulty and Engagement. Difficulty as a driver of engagement, dynamic difficulty adjustment, the distinction between subjective and objective difficulty, and this study's position on the objective side.
2.3 Personas for Player Diversity
2.3.1 Procedural and LLM personas. Holmgård et al., MIMIC and the player-type evidence that motivates personas; this study targets difficulty rather than coverage.
2.3.2 Evidence on persona effects. Role-play prompting, factual accuracy, the randomness of persona effects, the mediating condition of Licato et al. and the behavioral condition for this study.
2.4 Multi-Agent Debate. Debate types and consensus mechanisms, the conditional benefit of debate, persona drift in debate, why game competence differs from human likeness, and the arrangement and consensus this study uses, with the reason.
2.5 Research Gap and Positioning
2.5.1 The trade-off between generality and human likeness. Hand-crafted, learned and LLM playtesters compared.
2.5.2 Open questions. Repeated-run consistency, agreement under several playstyles, and persona behaviour in a debate.
2.5.3 Positioning within the gap. Personas from Holmgård et al., consensus from Liang et al., difficulty measurement from Xiao and Yang, validated as a system.

Tables: **2.1** automated playtesting approaches (method, example, game scope, human data or training needed, output, limitation). **2.2** LLM playtesters and debate studies (study, game, agents, measure, finding, what remains open).

### Chapter 3 Research Methodology (about 7,600 words)

The current Chapter 3 v2 is 5,001 words and already carries most of this material. The v2 with the new 3.1 overview, the Cautious instruction quote, Appendix A and the Chapter 3 guide pass is now in the full thesis build; the remaining revision is still pending. The revision adds an overview with the whole-study figure, implementation detail, explicit formulas, a real prompt and run excerpt, plus a provenance section.

3.1 Overview of the Study (about 340 words). The three stages at a high level, with Figure 3.1. The detailed counts and procedures are left to 3.3, 3.4 and 3.5, so the overview stays at the level of the whole study.
3.2 Multi-Agent Playtester Design
3.2.1 Personas. The GM, Bold, Cautious and Casual, the exploration and exploitation trade-off, why one advisor per playstyle, and the exact instruction and per-turn task of each persona. The exact Cautious instruction is quoted in 3.2.1, while the complete prompt set sits in Appendix A.
3.2.2 Bridge and Game Knowledge. The rules of Wordle (a hidden five-letter word, six guesses, green, yellow and gray feedback and a loss after six), public state only, the keyboard-style letter summary, the allowed-guess list, the JSON decision, the schema and format rule, the repair object and the game knowledge shared by all agents. The section explains the two-message request, the schema and the format rule; the complete prompt set sits in Appendix A.
3.2.3 Debate Protocol. The GM proposal, three independent advisors under the parallel rule, the GM review, round and repair limits, and Figure 3.3, one logged game on puzzle 1008. Figure 3.4 shows the two debate rounds behind RESIN.
3.2.4 Implementation and Logging (new). The LangGraph topology, one node per advisor, decision parsing and validation, repair re-asks, run checkpoints, call recording and turn statistics. Figure 3.5 shows the opening and closing turns of one run record, with the middle cut and marked. The call record of the opening turn moves to Appendix E as Table E.1.
3.3 Human Baseline
3.3.1 Data source and cleaning. Engaging Data, the 1,865 archived puzzles, the four removed puzzles, the 1,861 eligible puzzles.
3.3.2 Loss scoring and the seven-bin distribution. Why a loss is scored 7, how the bins are built, and why the mean is the per-puzzle baseline.
3.3.3 Tercile split. Cut-points 4.07 and 4.42, T1 to T3, the quartile check and why terciles match the categories of RQ2.
3.4 Study Design
3.4.1 Conditions. C1 persona debate, C2 single agent, C3 debate without personas, and the two planned contrasts.
3.4.2 Puzzles and sample size. The 100-puzzle draw, the 25/22/28/25 quartile composition, the 1,729-puzzle pool, the power simulation and the ten runs per puzzle.
3.4.3 Configuration and run. DeepSeek-V4.1-Flash, thinking enabled at low effort, 8,192 tokens, JSON mode, six guesses, three rounds, two repairs, 300 s timeout and the dates of the run.
3.4.4 Reproducibility and Data Provenance (new). Frozen configuration tag, clean working tree, one model snapshot, manifest and data hashes, retries, spend and the analysis command.
3.5 Measures
The analysis reports values and p-values without resampling. The ICC intervals come from the F distribution, the correlation p-values from the t-test, and the condition and persona tests from Wilcoxon and Friedman. The bootstrap intervals of the pilot are not used.
3.5.1 Consistency. Within-puzzle SD, ICC(1,1) and ICC(1,10), with the F-distribution interval and the formulas.
3.5.2 Agreement with Human Difficulty. Spearman rho, Pearson r, bias, MAE, constant baseline, bias-corrected MAE, tercile match, adjacent match and quadratic-weighted kappa, with formulas.
3.5.3 Persona Behavior. GM retention, adoption, agreement, non-candidate share, same-word dissents and the position-matched check.
3.5.4 Contrasts and Robustness Checks. Paired Wilcoxon tests per puzzle, Holm correction, quartiles, missing-as-loss and the pooled seven-bin check.
3.6 Summary of the Method (about 250 words). The design in one page, without new claims.

Figures: **3.1** the study from data to analysis, a three-stage overview (new; replaces the old pipeline figure). **3.2** the Multi-Agent Playtester (existing). **3.3** one logged game on puzzle 1008 (existing, in 3.2.3). **3.4** the two debate rounds behind RESIN (new, in 3.2.3). **3.5** the opening and closing turns of one run record, cut in the middle (new, in 3.2.4). **3.6** human difficulty distribution and the tercile cut-points (new, from the clean CSV and `terciles.json`).

Listing: **3.1** the exact Cautious system message and user message, in 3.2.2 (new).

Tables: **3.1** personas (existing). **3.2** conditions (existing). **3.3** measures (existing). **3.4** frozen configuration (new). **3.5** sample composition by tercile and quartile (new). **3.6** message anatomy, from system message to repair message (new, in 3.2.2). The call record of the opening turn is Table E.1 in Appendix E.

### Chapter 4 Results (about 5,500 words)

4.1 Overview of the Played Games
4.1.1 Completion, wins and losses. 1,000 games per condition, win rates of 99.7, 97.6 and 99.6 percent, and the failed attempts that were retried.
4.1.2 Score distributions. Mean, median, spread and the seven bins of each condition, against the human distribution of the same 100 puzzles.
4.1.3 Difficulty by tercile. How each condition scores in T1, T2 and T3, and where the level shift against humans comes from.
4.2 Consistency of Outcomes (RQ1)
4.2.1 Within-puzzle variability. Mean, median and maximum within-puzzle SD, pooled SD, and the spread across the 100 puzzles.
4.2.2 Intraclass correlation. ICC(1,1), ICC(1,10), both intervals, the F value and what a single game and a ten-run mean carry.
4.2.3 Exact repeats and pairwise differences. Exact-match rate and mean pairwise absolute difference, which show how often two runs of one puzzle end identically.
4.2.4 Contrasts in consistency. C3 minus C2 lowers the within-puzzle SD by 0.136, C1 minus C3 raises it by 0.100, both after Holm correction.
4.3 Agreement with Human Difficulty (RQ2)
4.3.1 Rank and value correlations. Spearman rho of 0.695, 0.750 and 0.742, Pearson r of 0.747, 0.779 and 0.795, all with p-values.
4.3.2 Bias and absolute error. The playtester needs 0.43 to 0.48 guesses fewer than humans, and MAE stays between 0.529 and 0.552.
4.3.3 Constant baseline and bias-corrected error. The constant baseline of 0.346, and why only C2 undercuts it once the level shift is removed.
4.3.4 Tercile agreement and confusion. Exact matches of 0.61, 0.69 and 0.67, adjacent matches of 0.95 to 0.99, and QWK of 0.64, 0.75 and 0.64.
4.3.5 Contrasts in agreement. No difference in absolute or signed error survives, and the rho differences stay descriptive.
4.4 Distributional Agreement
4.4.1 Pooled seven-bin distributions. The share of games ended in each bin per condition and per tercile, against the human shares.
4.4.2 Wasserstein distance by tercile. W1 of 0.42 to 0.63, and why the hardest tercile does not carry the largest distance.
4.5 Persona Behavior
4.5.1 GM retention and debate rounds. Retention of 72.9 percent in C1 and 66.6 percent in C3, the share of turns stopped by the GM and by the round cap, and the mean number of rounds.
4.5.2 Advisor adoption and agreement. Adoption of 19.8, 13.3 and 13.7 percent in C1, agreement of 66.8, 20.9 and 52.9 percent, and the neutral advisors at about 29.7 percent each.
4.5.3 Non-candidate share. Cautious at 79.2 percent, Bold at 0.02 percent, Casual at 0.62 percent and the neutral advisors at 5.6 percent.
4.5.4 Independent dissents and same-word shares. How often two advisors name the same alternative although neither sees the other's advice.
4.5.5 Position-matched persona check. Cautious minus Bold gives 79.0 percentage points in C1, the second neutral minus the first gives 0.1 percentage points in C3, and the gap holds on all 100 puzzles.
4.5.6 Differences across advisors. The descriptive Cautious-versus-Bold Wilcoxon and the Friedman test across the three neutral advisors.
4.6 Robustness Checks
4.6.1 Quartile split. Exact, adjacent and QWK values under D1 to D4, and what changes.
4.6.2 Missing games as losses. The check returns the main result, since every game completed after one retry.
4.6.3 Summary of sensitivity. Which conclusions survive the alternative splits and which measures are too coarse at this sample size.
4.7 Cost and Runtime
4.7.1 Tokens and calls. Prompt and completion tokens per condition, and calls per game of 38.7, 3.9 and 35.9.
4.7.2 Wall-clock time and retries. Seconds per game of 216, 18 and 283, the retried attempts and the total spend of 48.51 US dollars.
4.7.3 Cost against stability. The debate without personas buys a lower within-puzzle SD for about twelve to sixteen times the output tokens of the single agent.
4.8 Summary of Results (about 400 words). The answers to RQ1 and RQ2, the persona finding and the cost finding, in plain order.

Figures: **4.1** score distribution by condition and human. **4.2** puzzle mean against human mean, one panel per condition. **4.3** tercile confusion matrices. **4.4** within-puzzle SD per condition. **4.5** persona behaviour, non-candidate share, adoption and agreement. **4.6** cost per game.

Tables: **4.1** completion and score overview. **4.2** consistency measures with intervals. **4.3** consistency contrasts. **4.4** agreement measures with p-values. **4.5** tercile confusion matrices. **4.6** agreement contrasts. **4.7** seven-bin distributions and W1. **4.8** persona behaviour per advisor. **4.9** persona checks. **4.10** sensitivity checks. **4.11** cost per condition.

### Chapter 5 Discussion (about 4,000 words)

5.1 Consistency of the Persona Debate. Why the puzzle mean repeats, why one game does not, and how independent advisors act like repeated samples.
5.2 Agreement with Human Difficulty. Rank agreement survives the level shift, while absolute agreement is weak because the human means occupy a narrow band.
5.3 What the Personas Change. Cautious explores, Bold exploits and the GM keeps its own proposal most of the time, yet the outcomes do not agree with humans more closely.
5.4 The Debate, the Personas and the Cost. The debate buys stability, the personas buy behavioural variety, and neither buys accuracy.
5.5 Comparison with Prior Work
5.5.1 The single-agent playtester of Xiao and Yang. Their r of 0.624 and 5.12 guesses against a human mean of 3.97, and why this study plays better while still ranking the puzzles.
5.5.2 Personas and mediation. Licato et al. and the missing step that would turn persona arguments into weights.
5.5.3 Debate evidence. Du et al., Liang et al., Zhang et al. and Smit et al., and what the result adds to each.
5.6 Implications
5.6.1 For game developers. When a repeated-run ranking is enough and when the single agent is the better buy.
5.6.2 For researchers. Behavioural coverage as the next question, and the reference conditions as a template for ablations.
5.7 Threats to Validity
5.7.1 Internal validity. C1 minus C3 changes three things at once, the protocol differs from the pilot, and the speaking order remains fixed.
5.7.2 External validity. One game, one model, one prompt set and 100 puzzles.
5.7.3 Construct validity. Objective difficulty, the human mean as baseline, terciles and the loss score of 7.
5.7.4 Statistical conclusion validity. 100 puzzles, no test between correlations, and ten-run means with about 30 distinct values.
5.8 Summary of the Discussion (about 300 words).

Table: **5.1** this study against Xiao and Yang on game, model, runs per puzzle, mean guesses, human mean and rank correlation.

### Chapter 6 Conclusion (about 1,500 words)

6.1 Summary of Findings. RQ1 and RQ2 answered with their main values, and the persona finding.
6.2 Contributions. The playtester, the validation design, the persona evidence, the two reference conditions and the cost evidence.
6.3 Limitations. The main limits of the study, stated once and without repeating the validity section.
6.4 Future Work. More games, a coverage measure, a mediator, more puzzles, other models and a human evaluation.
6.5 Concluding Remarks. What a designer can take from the study.

### References

36 entries in IEEE style, from `docs/conference/references.bib`.

### Appendices

- **Appendix A. Agent Prompts and Persona Text.** <u>The exact prompt blocks of every agent.</u> The appendix separates the shared system block (schema and format rule), the shared user block (game rules, context fields and task placeholder) and the six agent-specific rows. It then assembles one complete Cautious request as an example. Chapter 3 shows the Cautious instruction in place, while this appendix gives the blocks for every agent.
- **Appendix B. CLI Log of the Example Game.** <u>The opening round and the final turn of the C1 game on puzzle 1008.</u> The log shows the opening debate round and the first Bold call of debate round 2, cuts with an ellipsis, gives the final debate round with all three advisors and then adds a second stop from debate round 2 of turn 2. The middle is cut, and the note explains the typical round and what the omitted turns contain. Chapter 3 condenses turn 2 into Figure 3.4; this appendix keeps the CLI wording.
- **Appendix C. Frozen Configuration and Analysis Command.** Every setting of the run, the environment versions and the exact commands for the three conditions and the analysis.
- **Appendix D. Full Result Tables.** The complete RQ1, RQ2, contrast, persona and distribution tables, including the values that Chapter 4 summarises.
- **Appendix E. Run Record and Data Provenance.** Dates, code revision, model snapshot, hashes, failed attempts, retry outcome, truncation counts and spend. Table E.1 gives the call record of the opening turn: role, attempt, prompt and completion tokens, latency, model and fingerprint.

## 4. Figures

| Number | Chapter | Content | Source | Status |
|---|---|---|---|---|
| 3.1 | 3.1 | The Wordle study from data to analysis, a three-stage overview | `figures/fig-study-flow.pdf` | new |
| 3.2 | 3.2 | The persona-based debate playtester | `final-conference/figures/fig-architecture.pdf` | reuse |
| 3.3 | 3.2.3 | One logged game on puzzle 1008 | `final-conference/figures/fig-example.pdf` | reuse |
| 3.4 | 3.2.3 | The two debate rounds behind RESIN | one run JSON | new |
| 3.5 | 3.2.4 | Opening and closing turns of a real run record, cut in the middle | one run JSON | new |
| 3.6 | 3.3.3 | Human difficulty distribution and tercile cuts | clean CSV and `terciles.json` | new |
| 4.1 | 4.1.2 | Seven-bin score distribution per condition and human | `runs.csv` | new |
| 4.2 | 4.1.3 | Puzzle mean against human mean, one panel per condition | `puzzle_summary.csv` | new |
| 4.3 | 4.3.4 | Tercile confusion matrices | `metrics.json` | new |
| 4.4 | 4.2.1 | Within-puzzle SD across the 100 puzzles | `puzzle_summary.csv` | new |
| 4.5 | 4.5 | Persona behaviour: non-candidate share, adoption and agreement | `persona_stats.csv` | new |
| 4.6 | 4.7 | Cost per game: tokens, calls and seconds | `metrics.json` | new |

## 5. Writing order

1. Assemble the skeleton: copy the three figures, add `references.bib`, write `build_thesis.py`, and produce a PDF with Chapters 1 to 3 only. This checks the format before new prose exists. Renumber the figure references of Chapter 3 v2 when the run record and the human difficulty figure are inserted.
2. Restructure and expand Chapters 1 and 2, then add the Chapter 3 additions (implementation, formulas, prompt and run evidence, provenance).
3. Write Chapter 4 from `experiments/final-analysis/metrics.json` and the CSVs. Every number is copied from the analysis output, not recomputed by hand.
4. Write Chapter 5, then Chapter 6, then the abstract.
5. Write Appendices A to E. Appendix A quotes the prompt text from `agent/personas.py` and the schema from `decision.py`. Appendix B repeats the CLI log of the example game, with the middle cut.
6. Generate the six result figures and place them in Chapter 4.
7. Run the style checker on every new or edited file, then a separate pass for <u>connectives</u> and <u>bullet points</u>. Cross-check every number against the metrics, and build the final PDF.

## 6. Files to create

```text
docs/thesis-1_1/
  OUTLINE.md                  this plan
  tasks/                      task lists, Chapter 1 first, and the placement map
  guide/                      the Chapter 1 language guide
  build_thesis.py             assembles and builds thesis.tex and thesis.pdf
  thesis.tex                  generated
  thesis.pdf                  generated
  references.bib              copied from docs/conference/references.bib
  figures/                    the TikZ sources, their PDFs and PNGs, and the new result figures
  sub/
    chapter 1/v2/             existing, expanded
    chapter 2/v2/             existing, restructured
    chapter 3/v2/             existing, expanded
    chapter 4/v1/             new
    chapter 5/v1/             new
    chapter 6/v1/             new
    appendices/v1/            new, Appendices A to E
```

## 7. Open decisions

1. **Chapter structure.** Six chapters, with Results and Discussion separate, as planned here. The alternative is five chapters, where Chapter 4 is Results and Discussion and Chapter 5 is the Conclusion.
2. **Persona analysis.** Keep it descriptive under two research questions, as in Chapters 1 to 3 v2 and the conference paper. The alternative is to restore RQ3 for the thesis, as the final plan still numbers it.
3. **Output.** PDF from LaTeX as the primary file, with an optional DOCX. The alternative is DOCX as the primary file, with the LaTeX kept only as a source.
4. **Length.** About 27,000 words, as planned here. A shorter 15,000-word version would fold the discussion into Chapter 4 and cut the appendices.
5. **Title page date.** December 2026, or the submission month the supervisors expect.
6. **Conference paper.** Keep the committed paper as it is and apply the connective pass to the thesis only (recommended), or also revise `final-conference.tex` and rebuild its PDF and DOCX.

## 8. Task tracking

The work is tracked in `tasks/`. Chapter 1 is first.

| File | Scope | Status |
|---|---|---|
| `tasks/README.md` | Task index and conventions | ready |
| `tasks/chapter-1.md` | Introduction, about 2,000 words | ready to start |
| `tasks/placement-map.md` | Where the prompts and the method sit | ready |

Chapter 1 applies the language guide in `guide/1 The Language of Chapter 1.pdf`. The guide requires a closing structure preview, so 1.7 names the chapters and the style checker records that exception. The other chapters receive their task files after Chapter 1 is done.
