# 5-Minute Thesis Presentation Outline and Spoken Script (10 Slides)

- **Decks:**
  - `thesis-slides-5min.pptx` (Full-slide figures on Slides 5–9)
  - `thesis-slides-5min-keypoints.pptx` (Single figure + key points on Slides 5–9)
- **Total Duration:** 5 minutes 00 seconds (691 spoken words at ~138 words/minute)

---

## Slide 1: Title Slide (00:00 - 00:20 | 0:20)

- **On Slide:** Title, subtitle, author (Muhammad Haydar Maulana) and supervisors (Dr. Arfive Gandhi S.T., M.T.I.; Dr. Eng. Jati Hiliamsyah Husen S.T., M.Eng.)

**Spoken Script:**

Good morning. This presentation reports a validation study on a persona-based multi-agent language model playtester. It covers the background, the research gap, the contributions, the Wordle experimental design and the empirical results across three thousand games. Together, these findings show how debate and personas affect objective difficulty estimation. The next slide introduces the playtesting problem.

---

## Slide 2: Game Difficulty & Playtesting (00:20 - 00:55 | 0:35)

- **On Slide:** Difficulty Balance • Manual Playtesting • Coded & RL Bots • Single-LLM Agents [1] (Xiao & Yang, 2025)

**Spoken Script:**

Balancing game difficulty matters because excessive challenge frustrates players while trivial tasks cause boredom. Designers normally evaluate difficulty through manual playtesting, yet repeated human sessions after every design change are expensive for indie developers. Coded bots require per-game engineering, whereas deep reinforcement learning plays in ways humans do not. Language model agents instead play directly from text rules, while Xiao and Yang show that single-agent difficulty tracks human players despite relying on one playstyle.

---

## Slide 3: Research Gap & Study Focus (00:55 - 01:30 | 0:35)

- **On Slide:** Open Gaps (Single-playstyle limit, unreported variance, persona drift) • Evaluation Targets (RQ1 consistency, RQ2 human closeness, Logs advisor divergence)

**Spoken Script:**

Three gaps therefore remain open in prior literature. Existing language model difficulty estimators use a single playstyle, omit run-to-run variance across repeated playthroughs and leave persona drift during debate untested. Consequently, this study evaluates two primary research questions alongside a behavioral log check. The first question measures outcome consistency across repeated runs, while the second evaluates closeness to human difficulty as logs verify whether personas diverge.

---

## Slide 4: Study Contributions & Benchmark (01:30 - 02:00 | 0:30)

- **On Slide:** Persona-Debate System • Wordle Benchmark (1,861 human baselines) • Controlled Baselines • Empirical Evidence

**Spoken Script:**

To address those gaps, this study makes four linked contributions. First, it builds a multi-playstyle consensus playtester where language model personas decide each move together. Second, it validates the system on Wordle, which offers short deterministic turns alongside one thousand eight hundred sixty-one public human puzzle baselines. Third, it benchmarks the system against Single Agent and Neutral Debate baselines to deliver empirical evidence on reliability, human closeness and persona behavior.

---

## Slide 5: Multi-Agent Playtester Architecture (02:00 - 02:35 | 0:35)

- **On Slide:** `fig-architecture-tikz.png` (Wordle engine, Bridge, Game Master, Bold, Cautious, Casual)

**Spoken Script:**

This diagram shows the playtester architecture surrounding the external Wordle engine. A text bridge renders public letter feedback into structured JSON while concealing the hidden answer, the six-guess limit and human scores. On each turn, a neutral Game Master proposes a guess while Bold, Cautious and Casual advisors critique it independently under parallel visibility. Bold targets immediate wins, Cautious eliminates untested letters and Casual favors familiar words across at most three debate rounds.

---

## Slide 6: Three-Stage Validation Pipeline (02:35 - 03:05 | 0:30)

- **On Slide:** `fig-study-flow.png` (Data preparation -> 100 puzzles -> 3 conditions x 1,000 games -> Analysis & Cost)

**Spoken Script:**

The validation pipeline runs in three fixed stages under one frozen DeepSeek-V4.1-Flash configuration. First, data preparation cleans the public archive into seven-bin distributions and draws one hundred stratified puzzles across easy, medium and hard terciles. Second, each puzzle is played ten times under Persona Debate, Single Agent and Neutral Debate, producing three thousand logged games. Third, the analysis compares those records against human puzzle averages without resampling.

---

## Slide 7: RQ1 — Outcome Consistency (03:05 - 03:40 | 0:35)

- **On Slide:** `slide-fig-rq1` (Within-puzzle SD & Intraclass Correlation ICC(1,1) vs ICC(1,10))

**Spoken Script:**

All three thousand games completed with win rates above ninety-seven percent. For the first research question on consistency, a single playthrough carries only moderate reliability, with single-run intraclass correlation between 0.51 and 0.60. However, averaging ten runs raises intraclass correlation above 0.91 in every condition, capturing most between-puzzle difficulty signal. Paired Wilcoxon tests confirm that Neutral Debate lowers within-puzzle spread to 0.500 guesses, whereas personas raise spread to 0.600 guesses.

---

## Slide 8: RQ2 — Closeness to Human Difficulty (03:40 - 04:15 | 0:35)

- **On Slide:** `slide-fig-rq2` (100 Puzzle Means vs Human Baselines for Single Agent, Neutral Debate and Persona Debate)

**Spoken Script:**

For the second research question on human closeness, all three conditions track human puzzle order strongly across the one hundred puzzles. Spearman rank correlation reaches 0.750 for Single Agent, 0.742 for Neutral Debate and 0.695 for Persona Debate. Every regression line sits about 0.45 guesses below the dotted human equality line because the playtester solves puzzles half a guess faster. Single Agent achieves the highest tercile match at sixty-nine percent, while paired error contrasts show no accuracy gain from debate.

---

## Slide 9: Persona Divergence & Runtime Cost (04:15 - 04:40 | 0:25)

- **On Slide:** `slide-fig-behavior` (Non-Candidate Exploration % and API Calls & Runtime per Game)

**Spoken Script:**

Turn logs confirm that the personas diverge sharply rather than conforming to peers. After turn one, Cautious proposes letter-eliminating non-candidate words in 79.2 percent of suggestions against 0.02 percent for Bold and 5.6 percent for Neutral Advisors. Even so, the Game Master retains its initial proposal in 72.9 percent of turns. Meanwhile, debate requires roughly thirty-six to thirty-nine calls and over three minutes per game, compared with four calls and eighteen seconds for Single Agent.

---

## Slide 10: Key Takeaways (04:40 - 05:00 | 0:20)

- **On Slide:** 01 Reliable 10-Run Signal • 02 Strong Difficulty Ranking • 03 Single-Agent Efficiency

**Spoken Script:**

In conclusion, three findings summarize this study. First, ten-run averages yield reliable difficulty scores with intraclass correlation above 0.91 across all groups. Second, language model playruns preserve human difficulty rank order despite a uniform half-guess shift toward easier scores. Third, playstyle personas create genuine exploratory diversity, yet Single Agent matches human closeness at ten times lower cost. Thank you for listening.
