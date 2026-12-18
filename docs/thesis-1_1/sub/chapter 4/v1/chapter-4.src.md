# CHAPTER 4 RESULTS

This chapter reports the results of the 3,000 games played under the three conditions. It first describes the completed games and their score distributions, after which it answers the first research question on consistency and the second research question on closeness to human difficulty. The chapter then examines debate behavior and cost. All values come from the final analysis of the fixed records, with no resampling.

## 4.1 Overview of the Played Games

The Persona Debate, Single Agent and Neutral Debate conditions (as described in Section 3.4.1) each completed all 1,000 scheduled games, which gave 3,000 completed records for the analysis. Some attempts failed before completion, so the runner retried them from the saved state. Table 4.1 summarizes attempts, failures, win rate and score for each condition. The Single Agent completed every attempt without a failure but had the lowest win rate and 24 losses, while Persona Debate had three losses and Neutral Debate had four losses.

| Condition | Attempts | Failed | Win rate | Mean score | Median | SD |
|---|---|---|---|---|---|---|
| Persona Debate | 1,023 | 23 | **0.997** | **3.824** | 4.0 | 0.916 |
| Single Agent | 1,000 | 0 | 0.976 | 3.872 | 4.0 | 0.979 |
| Neutral Debate | 1,032 | 32 | 0.996 | 3.833 | 4.0 | **0.880** |

Table: Completion and score overview for the three conditions.

The Single Agent therefore lost more games than either debate condition, although it had no failed attempts. All three conditions needed fewer than four guesses on average. Their score distributions had similar spreads, with Neutral Debate the narrowest and Single Agent the widest. Human players on the same 100 puzzles had an overall distribution with shares of 0.001 in score 1 and 0.037 in score 2. The shares were 0.211 in score 3, 0.356 in score 4, 0.245 in score 5, 0.104 in score 6 and 0.045 in score 7. The playtester distributions shifted toward the middle scores, since no condition recorded a score of 1 and all three placed most games in scores 3 and 4. For example, Persona Debate ended 0.409 of its games in score 4 and 0.355 in score 3, while Single Agent ended 0.425 in score 4 and 0.344 in score 3. Neutral Debate ended 0.402 in score 4 and 0.373 in score 3, so its mass concentrated slightly more in score 3 than the other two conditions. The loss share was 0.003 in Persona Debate, 0.024 in Single Agent and 0.004 in Neutral Debate, all below the human loss share of 0.045.

The human means (as defined in Section 3.3) are reported with the system means and signed errors in Table 4.2. The system means followed the same order as the human means in all three conditions, although the levels were lower than the human means. The average signed error (as defined in Section 3.5.2) was negative in every tercile and condition, which repeated the level shift toward fewer guesses. Its smallest magnitude appeared in T3 for Single Agent and Neutral Debate, while Persona Debate stayed close to the same value across terciles. Thus, the level shift persisted from easy to hard puzzles rather than appearing only in one group.

| Tercile | Human mean | Persona Debate mean (error) | Single Agent mean (error) | Neutral Debate mean (error) |
|---|---|---|---|---|
| T1 | 3.842 | 3.267 (-0.575) | 3.312 (-0.529) | 3.288 (-0.554) |
| T2 | 4.249 | 3.842 (-0.407) | 3.791 (-0.458) | 3.745 (-0.504) |
| T3 | 4.795 | 4.347 (**-0.448**) | 4.494 (**-0.301**) | 4.447 (**-0.348**) |

Table: Mean per-puzzle human and system scores by tercile, with signed errors in parentheses.

## 4.2 Consistency of Outcomes (RQ1)

The first research question (RQ1, as stated in Section 1.3) asked how consistent the playtest outcomes were across repeated runs. Within-puzzle variability was summarized by the mean, median and maximum within-puzzle standard deviation (SD), together with the pooled within-puzzle SD (as defined in Section 3.5.1). Table 4.3 reports these measures for each condition. Neutral Debate had the lowest mean, median and pooled SD, followed by Persona Debate and Single Agent. Maximum SDs exceeded one guess in every condition, so each condition had at least one puzzle with wide variation across its ten runs.

| Condition | Mean SD | Median SD | Max SD | Pooled SD |
|---|---|---|---|---|
| Persona Debate | 0.600 | 0.568 | 1.160 | 0.643 |
| Single Agent | 0.636 | 0.600 | 1.333 | 0.688 |
| Neutral Debate | **0.500** | **0.483** | 1.350 | **0.561** |

Table: Within-puzzle variability measures for the three conditions under RQ1.

![Consistency outcomes for the Persona Debate, Single Agent and Neutral Debate. The left panel shows the within-puzzle standard deviation of each puzzle, with boxes, individual puzzles and means. The right panel shows ICC(1,1) and ICC(1,10) for each condition.](figures/slide-fig-rq1.png){width=100%}

Individual puzzles in every condition spread widely around their condition mean in Figure 4.1, with within-puzzle SD values ranging from near zero to above 1.1. Because the distributions overlap heavily, the lower mean for Neutral Debate reflects a modest downward shift rather than a separate group of puzzles. The right panel of Figure 4.1 shows that the ten-run mean had a much higher ICC than a single run in every condition. The figure therefore shows that the average differences in Table 4.3 come from small shifts in broadly similar puzzle-level distributions.

The intraclass correlation (ICC, Table 4.4) partitions the score variation into variation between puzzles and variation within puzzles (as defined in Section 3.5.1). Neutral Debate had the highest ICC(1,1), while Persona Debate and Single Agent were nearly identical. For the mean of ten runs, ICC(1,10) was high in every condition and was highest in Neutral Debate. Consequently, a single game carried moderate information about puzzle difficulty, whereas the ten-run mean carried most of the between-puzzle signal in every condition.

| Condition | ICC(1,1) | 95% CI | ICC(1,10) | 95% CI |
|---|---|---|---|---|
| Persona Debate | 0.511 | [0.434, 0.594] | 0.913 | [0.885, 0.936] |
| Single Agent | 0.508 | [0.431, 0.591] | 0.912 | [0.883, 0.935] |
| Neutral Debate | 0.595 | [0.522, 0.672] | **0.936** | [0.916, 0.953] |

Table: Intraclass correlation measures for the three conditions under RQ1.

The condition contrasts used paired per-puzzle differences across the 100 puzzles with two-sided Wilcoxon signed-rank tests and Holm correction (as described in Section 3.5.4). Neutral Debate minus Single Agent lowered the within-puzzle SD by 0.136 over 88 non-tied puzzles (Holm p < 0.001), so removing the personas reduced within-puzzle variability. By contrast, Persona Debate minus Neutral Debate raised the within-puzzle SD by 0.100 over 91 non-tied puzzles (Holm p < 0.001). Adding the personas therefore increased variability relative to the Neutral Debate. The overall descriptive difference Persona Debate minus Single Agent was -0.036 in within-puzzle SD and was not tested, since it combined the debate and persona effects.

## 4.3 Closeness to Human Difficulty (RQ2)

The second research question (RQ2, as stated in Section 1.3) asked how close the difficulty estimates were to human difficulty. Spearman rank correlation and Pearson correlation were computed across the 100 puzzle means (as defined in Section 3.5.2). Both carried p-values below 0.001 in every condition. Table 4.5 reports the correlations and other closeness measures. Single Agent had the highest Spearman ρ and Neutral Debate had the highest Pearson r. All three correlations were strong, which indicates that all conditions ordered and tracked the human difficulty means to a similar degree. The rank differences between conditions were small: Neutral Debate minus Single Agent was -0.0085, Persona Debate minus Neutral Debate was -0.0472 and Persona Debate minus Single Agent was -0.0557. Figure 4.2 plots the puzzle means against human means and summarizes the correlations and tercile matches.

![Puzzle means against human means and category agreement for the Persona Debate, Single Agent and Neutral Debate. The scatter panel plots puzzle means against human means with regression lines for the Persona Debate and Single Agent. The bar panel shows Spearman ρ and the exact tercile match rate for all three conditions.](figures/slide-fig-rq2.png){width=100%}

The scatter panel of Figure 4.2 places most puzzle means below the diagonal, so the plotted conditions needed fewer guesses than humans while still following the same upward trend. The regression lines for Persona Debate and Single Agent run close together, which matches their similar rank correlations. The bar panel compares the rank correlations and exact tercile match rates across the three conditions. The figure therefore shows a common ordering of puzzle difficulty despite the level shift.

The playtester needed fewer guesses than humans in every condition, so the signed error was negative throughout (Table 4.5). Neutral Debate had the smallest absolute error, followed closely by Single Agent, while Persona Debate had the largest. Bias-corrected MAE values were close across conditions. This shows that much of the absolute error came from the common level shift rather than from differences in puzzle ordering.

| Condition | Spearman ρ | Pearson r | Signed error | MAE | Bias-corrected MAE | Tercile exact | Quadratic κ |
|---|---|---|---|---|---|---|---|
| Persona Debate | 0.695 | 0.747 | -0.476 | 0.552 | 0.369 | 0.61 | 0.642 |
| Single Agent | **0.750** | 0.779 | **-0.428** | 0.533 | **0.339** | **0.69** | **0.746** |
| Neutral Debate | 0.742 | **0.795** | -0.467 | **0.529** | 0.351 | 0.67 | 0.642 |

Table: Closeness measures for the three conditions under RQ2. The constant baseline MAE was 0.346.

The constant baseline predicted the human mean of each puzzle with the average human mean of the sample. Only Single Agent undercut this baseline after bias correction, while Persona Debate and Neutral Debate remained above it. Therefore, the small improvement over a constant guess appeared only in the Single Agent condition and the difference was modest. For Persona Debate and Neutral Debate, the puzzle-level signal beyond a constant offset did not reduce average absolute error below the baseline. This result qualifies the strong correlations, since rank order can be preserved while absolute error remains near the level of a constant prediction.

Tercile comparison mapped every system mean to T1, T2 or T3 at the human cut-points and compared the labels with the human tercile (as defined in Section 3.5.2). Table 4.5 reports the exact-match rates and quadratic-weighted κ, while Table 4.6 reports the confusion counts. Single Agent had the strongest category agreement on all three measures and Persona Debate and Neutral Debate shared the same κ. Most errors fell in adjacent categories. The largest confusion appeared for human T2, which the conditions split across both neighboring categories. Only Persona Debate and Neutral Debate placed any human T1 puzzles in T3. Figure 4.3 shows the exact-match rate within each human tercile.

| Condition | Human tercile | System T1 | System T2 | System T3 |
|---|---|---|---|---|
| Persona Debate | T1 | **24** | 8 | 1 |
| Persona Debate | T2 | 7 | **15** | 11 |
| Persona Debate | T3 | 2 | 10 | **22** |
| Single Agent | T1 | **24** | 9 | 0 |
| Single Agent | T2 | 8 | **18** | 7 |
| Single Agent | T3 | 1 | 6 | \underline{\textbf{27}} |
| Neutral Debate | T1 | \underline{\textbf{25}} | 5 | 3 |
| Neutral Debate | T2 | 6 | \underline{\textbf{19}} | 8 |
| Neutral Debate | T3 | 2 | 9 | **23** |

Table: Tercile confusion counts between human and system categories.

![Exact-match rate by human tercile for the Persona Debate, Single Agent and Neutral Debate.](figures/fig-terciles.pdf){width=100%}

The exact-match rate varied by tercile in every condition. All three conditions matched T1 and T3 puzzles more often than T2 puzzles, with Single Agent reaching the highest single rate in T3. Neutral Debate had the best rate in T1, while Persona Debate had the lowest rate in T2. The chart therefore shows that most of the category error came from the middle tercile rather than from the extremes.

Table 4.7 reports the paired Wilcoxon contrasts in absolute error and signed error. Neither contrast produced a difference that survived Holm correction, so the two contrasts differed little in absolute or signed error. The overall Persona Debate minus Single Agent descriptive difference was 0.018 in absolute error and -0.048 in signed error. Thus, the debate and the personas did not change absolute or signed error in a detectable way at this sample size, even though the point estimates differed slightly.

| Contrast | Measure | Non-tied puzzles | Mean difference | Holm p |
|---|---|---|---|---|
| Neutral Debate - Single Agent | Absolute error | 86 | -0.0046 | 0.8954 |
| Neutral Debate - Single Agent | Signed error | 87 | -0.0390 | 0.6595 |
| Persona Debate - Neutral Debate | Absolute error | 91 | 0.0230 | 0.7532 |
| Persona Debate - Neutral Debate | Signed error | 91 | -0.0090 | 0.7093 |

Table: Paired Wilcoxon contrasts in closeness measures for the debate and persona effects.

## 4.4 Debate Behavior

Debate behavior was measured from the turn logs of Persona Debate and Neutral Debate, because Single Agent had no advisors (as defined in Section 3.5.3). Persona Debate retained the GM proposal more often than Neutral Debate, as Table 4.8 reports. Persona Debate ended 2,853 turns by a GM stop and 968 turns at the round cap. Neutral Debate ended 3,155 turns by a GM stop and 674 turns at the cap. The mean number of debate rounds was 2.27 in Persona Debate and 2.06 in Neutral Debate. Hence, Persona Debate reached the three-round cap more often and used slightly more debate rounds than Neutral Debate.

Adoption measured how often the played word came from an advisor, while agreement measured how often an advisor kept the GM proposal in every debate round. Table 4.8 reports the advisor rates. In Persona Debate, Bold had the highest adoption rate among the persona advisors and Cautious had the lowest agreement rate, while Casual fell between them. In Neutral Debate the three neutral advisors behaved almost identically. Thus, the playstyle advisors dissented far more often than the neutral advisors and Cautious agreed with the GM proposal least often.

The non-candidate share measured how often an advisor suggested a word that could no longer be the answer after the first turn (as defined in Section 3.5.3). Cautious suggested non-candidates far more often than any other advisor, whereas Bold and Casual stayed close to candidate answers. The three neutral advisors in Neutral Debate had similar non-candidate shares. Consequently, the Cautious playstyle produced a large share of exploratory guesses, while Bold stayed almost entirely on candidate answers. The gap between Cautious and Bold was far larger than the small differences among the neutral advisors. The non-candidate shares are shown in Figure 4.4.

The same-word share counted dissents that named the same alternative as another advisor in the same debate round, although neither advisor saw the other's suggestion under the parallel protocol. In Persona Debate Casual had a much higher same-word share than Cautious. In Neutral Debate the third neutral advisor had a higher share than the second. The first advisor had no earlier speaker in the round, so its same-word share was undefined. These values show that independent advisors sometimes converged on the same alternative, especially in the second and third speaking positions. Under the parallel protocol, however, the advisors answered without seeing the same-round suggestions, so this overlap reflects shared criticism rather than copying.

The position-matched check compared the Cautious minus Bold non-candidate gap in Persona Debate with the gap between the second and first neutral advisors in Neutral Debate. Persona Debate had a mean gap of 79.0 percentage points, while Neutral Debate had a mean gap of 0.1 percentage points. The mean difference between the two gaps was 78.9 percentage points. A Wilcoxon signed-rank test over the 100 puzzles gave p < 0.001. The test therefore satisfied the condition for the personas to count as working and held on all 100 puzzles. Thus, the playstyle gap depended on the persona text rather than on speaking position.

The descriptive comparison within Persona Debate found a large Cautious minus Bold non-candidate difference across non-tied games (Wilcoxon p < 0.001). In Neutral Debate the Friedman test across the three neutral advisors gave p = 0.992. Therefore, the neutral advisors did not differ across speaking positions, while the Cautious and Bold advisors differed strongly. Taken together, the checks show that the playstyle gap came from the persona text and that the neutral advisors did not diverge by slot.

| Condition | Agent | Adoption or retention | Agreement | Non-candidate share | Same-word share |
|---|---|---|---|---|---|
| Persona Debate | Game Master | 0.729 |  |  |  |
| Persona Debate | Bold | 0.198 | 0.668 | 0.0002 |  |
| Persona Debate | Cautious | 0.133 | 0.209 | 0.7921 | 0.0102 |
| Persona Debate | Casual | 0.137 | 0.529 | 0.0062 | 0.2779 |
| Neutral Debate | Game Master | 0.666 |  |  |  |
| Neutral Debate | Neutral 1 | 0.297 | 0.734 | 0.0562 |  |
| Neutral Debate | Neutral 2 | 0.298 | 0.727 | 0.0557 | 0.2494 |
| Neutral Debate | Neutral 3 | 0.293 | 0.727 | 0.0571 | 0.3780 |

Table: Debate behavior per advisor in the two debate conditions.

## 4.5 Cost and Runtime

Cost differed sharply across the three conditions. Table 4.9 reports the mean prompt tokens, completion tokens, calls and seconds per game for each condition. Persona Debate and Neutral Debate used far more prompt tokens, completion tokens and calls per game than Single Agent. The two debate conditions therefore used roughly an order of magnitude more calls and output tokens than the Single Agent.

The Single Agent was the fastest condition by a wide margin, while Neutral Debate was the slowest (Figure 4.4). Provider errors interrupted 55 games, which were retried once from the saved state. The three conditions cost 48.51 US dollars in total. The runtime ordering followed the call counts.

Neutral Debate had the lowest within-puzzle SD, which was significantly lower than the Single Agent's (as reported in Section 4.2). That stability came at a substantial cost, since Neutral Debate used about sixteen times the output tokens and about nine times the calls of Single Agent. Persona Debate used about twelve times the output tokens of Single Agent. Therefore, the stability gain from debate was real but expensive, while the Single Agent remained the cheapest and fastest condition.

| Condition | Mean prompt tokens | Mean completion tokens | Mean calls | Mean seconds |
|---|---|---|---|---|
| Persona Debate | 33,646 | 29,752 | 38.7 | 215.7 |
| Single Agent | **2,033** | **2,513** | **3.9** | **17.8** |
| Neutral Debate | 29,814 | 41,059 | 35.9 | 283.2 |

Table: Cost and runtime per condition.

![Non-candidate exploration by advisor and mean calls and runtime per game for the three conditions. The left panel shows the share of non-candidate suggestions for each advisor group. The right panel shows mean calls and seconds per game for the Persona Debate, Single Agent and Neutral Debate.](figures/slide-fig-behavior-cost.png){width=100%}

## 4.6 Summary of Results

The three conditions completed all 3,000 games and solved most puzzles, with the Single Agent losing the most. For RQ1, the ten-run mean carried high reliability in every condition, while Neutral Debate had the lowest within-puzzle variability. For RQ2, every condition correlated strongly with human difficulty, yet all needed fewer guesses than humans and only Single Agent undercut the constant baseline after bias correction. Tercile agreement was highest in Single Agent. Debate behavior showed that the personas shaped the advisors strongly. The position-matched check confirmed that the gap came from the persona text. The debate conditions achieved their stability at several times the calls and output tokens of the Single Agent.

## References

{{REFERENCES}}
