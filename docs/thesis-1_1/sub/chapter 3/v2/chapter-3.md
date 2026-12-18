# CHAPTER 3 RESEARCH METHODOLOGY

To address the research gap established in Chapter 2, this chapter details the Multi-Agent Playtester and the validation study designed to evaluate it. Building on the single-agent LLM difficulty benchmark reviewed earlier, the system combines playstyle personas with multi-agent debate to play Wordle and log objective difficulty outcomes. The chapter first outlines the three-stage research pipeline from public Wordle archive preparation to statistical analysis. It then describes the bridge, the debate protocol and the shared game knowledge, after which it derives the human baseline from public Wordle records. Next, it specifies the three experimental conditions, the puzzle sample and the execution configuration before defining the measures that answer RQ1, RQ2 and the persona behavior analysis from Chapter 1. Every experimental setting was fixed prior to the final runs so that all results stem from a single configuration.

## 3.1 Overview of the Study

![The Wordle study from data to analysis. The three stages run from the public archive and the fixed puzzle list, through the three conditions of the Multi-Agent Playtester, to the analysis. Each condition contributes 1,000 games, after which the three sets of records merge into 3,000 games. The dashed route carries the human mean of each puzzle to the analysis.](figures/fig-study-flow.pdf){width=100%}

The validation study was conducted in three sequential stages, moving from the public Wordle archive to a comparative analysis of three conditions against human puzzle means (Figure 3.1). In the first stage, the puzzle sample and corresponding human means were prepared. Subsequently, the second stage executed the sampled puzzles across all three experimental conditions. Once all gameplay records were logged, the third stage analyzed those records against the human difficulty baselines. Each stage produced an output that remained fixed for the next stage, enabling the entire experiment to be reproduced from the same puzzle list and configuration. Figure 3.1 illustrates these stages from left to right and marks the artifacts passed across each boundary.

The data-preparation stage in Figure 3.1 generated the fixed inputs required for execution. Public human records were obtained from the puzzle archive, from which a seven-bin score distribution (scores 1 to 7) and a human mean were computed for every valid puzzle. Once those outputs were prepared, a fixed list of 100 puzzles was sampled for the study. During the experimentation stage, this list was played across the Persona Debate, Single Agent and Neutral Debate conditions. The Persona Debate condition combined the Game Master with three persona advisors while every condition contributed 1,000 games. Because all three conditions shared one configuration fixed prior to execution, the resulting 3,000 games differed solely in the decision mechanism producing each guess.

The analysis stage in Figure 3.1 processed all 3,000 gameplay records generated during experimentation. It evaluated run-to-run consistency, closeness to human difficulty, debate behavior and the two pre-specified condition contrasts, while the human puzzle means entered along the dashed path from data preparation. The reporting step produced point estimates and p-values without resampling, after which the cost analysis summarized tokens, model calls and elapsed time per game. Figure 3.1 therefore maps every artifact and output to its corresponding stage, while the remaining sections detail the procedures behind each component.

## 3.2 Multi-Agent Playtester Design

Wordle is a single-player word puzzle in which a player must identify a hidden five-letter word within six guesses [1]. Following each guess, the game returns per-letter color feedback. Green indicates a correct letter in the right position, yellow indicates a letter present elsewhere in the word and gray (encoded as B in prompts) indicates an absent letter. A game terminates when all five positions match, whereas an unsolved puzzle after six guesses receives a score of seven in this study. The public game state therefore comprises only previous guesses and their feedback marks, keeping the target word concealed.

![The Multi-Agent Playtester for Wordle. The game under test is external to the system and drawn with a dashed edge, while the bridge passes the state and the guess between them.](final-conference/figures/fig-architecture-tikz.png){width=100%}


The Multi-Agent Playtester comprises three logical elements surrounding the external game engine: the bridge, the multi-agent debate module and the shared game knowledge. Because a language model cannot observe a visual game board directly [2], the bridge translates the public game state into structured text. The debate module consists of a Game Master (GM) and three advisors assigned distinct playstyle personas: Bold, Cautious and Casual. Within each debate round, the GM proposes a candidate guess and the three advisors critique it from their respective playstyles, either endorsing the proposal or suggesting an alternative word. The GM then reviews all feedback and retains or revises its guess, continuing for up to three debate rounds until the GM stops early or reaches the limit. Finally, the bridge validates the chosen word and submits it to the engine, whose feedback forms the state for the next turn. Game knowledge is injected directly into each agent's prompt rather than deployed as a separate runtime service.

In Figure 3.2, the external Wordle engine displays the feedback returned after guessing SLATE as an illustrative state. The letter S is misplaced and T is confirmed in place, while L, A and E are absent. The bridge converts this public state into text and passes it to the GM, after which the GM returns a validated final guess through the bridge. Throughout the debate, each advisor exchanges proposals and alternative suggestions with the GM.

### 3.2.1 Personas

The debate module consists of one GM and three playstyle advisors (Table 3.1), operating over game turns defined as one guess and its resulting feedback. On each turn, the GM proposes an initial guess from the public state described in Section 3.2. Each advisor then returns a word suggestion accompanied by a rationale, after which the GM finalizes the move. Consequently, the advisors never interact with the game engine directly.

| Persona | Role | Playstyle |
|--------------|----------------|--------------------------------------------------|
| Game Master | Managing agent | Neutral. Proposes a guess, evaluates every advisor's argument and keeps or revises its proposal. |
| Bold | Advisor | Plays to win now. Prefers guesses that could still be the answer, even at the risk of using more guesses later. |
| Cautious | Advisor | Plays not to lose. Prefers guesses that rule out the most remaining letters, even if they cannot be the answer. |
| Casual | Advisor | Plays like a typical daily player. Prefers common, familiar words and does not compute letter statistics. |

Table: The personas of the debate.

Human players exhibit diverse behavioral types rather than a single uniform playstyle [3]. In Wordle, a player can either exploit by guessing a viable solution or explore by playing a word that eliminates remaining letters. This explore-exploit trade-off reflects a well-established pattern in human decision making, where people seek additional information when more options remain [4]. Mathematically optimal play favors exploration [1], whereas human players tend to stay closer to previous guesses [5]. Accordingly, Bold advocates guesses capable of winning immediately, Cautious favors guesses that narrow the remaining letter space and Casual represents an everyday player choosing familiar words without computing letter frequencies.

The GM carries no playstyle persona so that it can neutrally weigh advisor arguments before keeping or revising its proposal. Exactly one advisor was assigned to each playstyle rather than adding redundant agents. Prior work shows that three-agent debates already yield clear gains [6], whereas larger exchanges cause agents to lose track of competing views [7]. Presenting one argument per playstyle on each turn kept the GM's review concise. Each persona was encoded in the agent's system message so that the playstyle was established before any game state arrived. Meanwhile, the per-turn task was placed in the user message. Example 3.1 reproduces the Cautious system instruction and per-turn task in full; the other three agents differed solely in the role described.

> **Example 3.1a. System instruction.** You are the Cautious advisor in a Wordle playtesting system. You prefer guesses that rule out the most remaining letters, even if the guess cannot be the answer. Critique the GM's proposal from this view and suggest a more informative guess if one exists. Your priority is never losing the game.

> **Example 3.1b. Per-turn task.** Critique the current GM proposal from the Cautious view. Suggest the guess that rules out the most remaining letters and explain why, even if it cannot be the answer. If the proposal is already the most informative guess, return it unchanged.

Every agent call was issued as a zero-shot request consisting of two messages. The system message supplied the persona instruction, the required JSON reply schema and a formatting rule, while the user message supplied the public game state and per-turn task. No worked examples, few-shot demonstrations or chain-of-thought exemplars were provided. Because agents retained no state across calls, earlier debate exchanges reached them exclusively through the transcript field. Re-sending the identical system instruction on every turn prevented playstyle drift, while the per-turn task remained constant as the game state evolved.

### 3.2.2 Bridge and Game Knowledge

The bridge reads the history of guesses and color marks from the engine and renders them into structured text alongside a letter summary. This letter summary serves the same role as the colored keyboard displayed to human players, listing confirmed, misplaced and absent letters without supplying any candidate word list. Neither the hidden target word, the guess limit nor the human baselines ever entered any prompt. This separation prevented the Multi-Agent Playtester from copying the difficulty scores against which it was evaluated. Figure 3.3 illustrates a complete game rendered through the bridge and solved in three guesses.

![One game of the Multi-Agent Playtester. Each row is a turn, with the guess and the feedback that the bridge renders as text. The game was solved in three guesses.](final-conference/figures/fig-example-tikz.png){width=100%}

In the reverse direction, the bridge accepts a final guess only if it is an unplayed word present in Wordle's 14,855-word allowed-guess vocabulary [8]. Every agent also receives identical game knowledge containing the game rules, the reply format and its persona instruction. The GM outputs a structured decision containing an action, a rationale and a stop flag. Each advisor outputs only an action and a rationale so that all proposals can be compared consistently. Any word outside the allowed list is rejected and returned for correction before reaching the engine. Example 3.2 reproduces the shared game rules verbatim.

> **Example 3.2. Game knowledge.** Guess the hidden five-letter word. G means the letter and position are correct. Y means an unmatched copy exists elsewhere. B means no unmatched copy remains. Exact matches are allocated before misplaced letters. Use an uppercase word from the allowed vocabulary. Repeated guesses are not permitted in this prototype. Use only the public history; do not invent feedback. The action field must contain only the five uppercase ASCII letters, with no instruction, spaces, or punctuation. known_letters restates the public feedback: pattern shows confirmed letters, misplaced letters are in the word but not at the listed 1-based positions, absent letters are not in the word, and exact_count gives known letter counts.

The shared game knowledge references several structured fields passed with every prompt. Table 3.2 defines each field using the post-SLATE state from Figure 3.2, where S is misplaced, T is confirmed and L, A and E are absent. The `known_letters` object summarizes the cumulative feedback marks, while `observation` carries the full public history without exposing the hidden answer, guess limit or human results.

| Field | Meaning | Value after SLATE |
|---|---|---|
| `rules` | Game rules and action format shared by every agent: how the hidden word and the green, yellow and gray marks work, allowed uppercase words, no repeats, public history only and a five-letter action. | Same text in every prompt |
| `observation` | Public game record from the engine. `history` lists the earlier guesses with their feedback, while `done` and `won` record whether the game ended and whether it was solved. | `game: wordle`, `word_length: 5`, `history: [...]`, `done: false`, `won: false` |
| `known_letters` | Letter summary computed from the feedback marks in `history`. It holds the four fields below. | `{pattern, misplaced, absent, exact_count}` |
| `known_letters.pattern` | Five slots for the hidden word. A letter marks a confirmed position; `_` marks an open position. | `_ _ _ T _`, which shows T at position 4 |
| `known_letters.misplaced` | Letters marked yellow, each in the hidden word but not at the listed 1-based positions. | `S` is in the word but not at position 1 |
| `known_letters.absent` | Letters marked gray, each absent from the hidden word. | `A`, `E`, `L` |
| `known_letters.exact_count` | Fixed copy count for a repeated letter. It is set when one copy of a letter receives a green or yellow mark and another copy of the same letter receives a gray mark. | `{}`; if one E were yellow and one E gray, it would be `{"E": 1}` |

Table: Fields of the game knowledge and public state sent in each prompt.

As introduced in Section 3.2.1, every model call uses the two-message request structure. The user message is formatted as a single JSON object combining the `game_context` (grouping `rules`, `observation` and `known_letters` from Table 3.2), the per-turn `task` and the debate control fields. Table 3.3 summarizes all top-level fields of the user message.

| Field | Meaning | Content in a call |
|---|---|---|
| `game_context` | Rules, public observation and letter summary for the game. | `rules`, `observation`, `known_letters` |
| `proposal` | Word that the GM most recently proposed. | The current GM guess, such as `RESIN` |
| `suggestions` | Advice given in the current debate round. | Empty for advisors under the parallel protocol and filled for the GM review |
| `transcript` | One line for every exchange already completed. | Earlier debate rounds only for a parallel advisor |
| `completed_rounds` | How many debate rounds the current turn has already finished. | `0` during debate round 1 |
| `task` | Per-turn instruction for the current agent call. | Critique the GM proposal or make a guess |
| `repair` | Correction object added after an invalid reply. | `validation_error`, `previous_decision` and `instruction` |

Table: Fields of the user message sent to an agent.


### 3.2.3 Debate Protocol

The debate protocol was adapted from Liang et al. [7], where a managing agent coordinates exchanges among multiple debating agents. Each game turn executes one or more debate rounds. A round begins with a GM proposal, after which each advisor inspects that proposal alongside the transcript of completed prior rounds (Table 3.3). Under the parallel protocol, advisors do not observe peer suggestions from the current round, ensuring independent responses within each round. Each advisor then either endorses the proposal or suggests an alternative word with a brief rationale. Subsequently, the GM reviews all three suggestions and retains or revises its guess to conclude the round. A new round then begins unless the GM sets the stop flag once further debate is unlikely to alter its choice.

The parallel visibility rule follows multi-agent debate designs in which agents inspect peer outputs only from earlier rounds [6]. This design eliminated speaking-order bias, because an advisor could not copy an alternative proposed earlier in the same round. By contrast, a sequential protocol would allow later advisors to anchor on earlier suggestions within the same round, confounding each persona with its speaking slot. The study therefore enforced parallel visibility even though advisors were invoked in a fixed programmatic order.

Each turn was capped at three debate rounds. Beyond the initial GM proposal, every debate round required three advisor calls and one GM review, totaling up to thirteen model calls for a full three-round turn. In addition, any reply failing schema or vocabulary validation was returned with a `repair` object (Table 3.3) quoting the validation error and rejected decision. Up to two repair attempts were permitted within the same turn, so a repair never initiated an extra debate round. Both caps kept failing turns bounded in latency and token cost across the 3,000-game study (Section 3.1).

Figure 3.4 unpacks the two debate rounds behind the second guess, RESIN, from Figure 3.3. In debate round 1, the GM revised its initial proposal to CRONY in response to Cautious advice favoring letter elimination. In debate round 2, the GM returned to RESIN and set the stop flag once the remaining advisors argued that CRONY could not solve the puzzle. Although the advisors named the same candidate words across both rounds, their rationales, the GM review and the stop flag evolved. Specifically, round 2 rationales responded directly to the round 1 transcript recording the shift to CRONY.

![Two debate rounds behind the second guess. Each advisor states a word, a reason and a decision. The GM proposes RESIN, revises to CRONY in debate round 1, then returns to RESIN and sets the stop flag in debate round 2. The stop line gives the GM's reason to continue or stop. The debate round 2 reasons respond to the debate round 1 transcript.](figures/fig-debate-room.pdf){width=100%}

## 3.3 Human Baseline

Human difficulty baselines were obtained from the public Engaging Data archive^[Engaging Data, "Wordle Guess Distribution," <https://engaging-data.com/wordle-guess-distribution/>.], which compiles per-puzzle guess distributions for historical Wordle puzzles. For each puzzle, the archive reports the proportion of human players solving it in each guess count from 1 to 6. Unsolved attempts were assigned a score of 7, yielding a seven-bin probability distribution over scores 1 through 7. The human mean of each puzzle was calculated as the expected value of this distribution, condensing the seven proportions into a single difficulty score. Prior to sampling, the archive was audited for data errors, removing four incomplete or anomalous entries. This cleaning retained 1,861 valid puzzles out of 1,865 archived entries.

The 1,861 valid puzzles were ranked from lowest to highest human mean and partitioned into three equal-sized terciles: T1 (easiest), T2 (medium) and T3 (hardest). The equal-frequency split placed the cut-points at 4.07 and 4.42 guesses rather than relying on arbitrary pre-selected thresholds. Both cut-points were fixed prior to running any final games so that all subsequent evaluations used identical category boundaries. Using more than three categories would introduce additional boundaries where minor estimation error in human means could shift puzzle labels. These same three terciles served both as the sampling strata and as the easy, medium and hard categories for RQ2.

## 3.4 Experimental Design

The study employed a quantitative system-validation design following the three-stage pipeline in Figure 3.1. All evaluation metrics were computed directly from logged gameplay outcomes rather than from subjective ratings or questionnaires, comparing the three conditions against the cleaned human puzzle means.

### 3.4.1 Conditions

Three experimental conditions were evaluated, differing exclusively in the decision-making setup that selected each guess (Table 3.4). Because the puzzle list, runtime settings and evaluation measures remained identical across all three conditions, observed differences could be attributed to the decision mechanism. Table 3.4 summarizes the agents, per-turn workflow and factor isolated by each condition. Persona Debate tested the full Multi-Agent Playtester, Single Agent removed the debate and Neutral Debate removed the personas.

| Condition | Persona Debate | Single Agent | Neutral Debate |
|---|---|---|---|
| Agents | GM and three playstyle advisors | One player agent | GM and three neutral advisors |
| Per turn | proposal, three advisors, review, up to three debate rounds | one decision | as in Persona Debate |
| Personas | Bold, Cautious and Casual | none | none |
| Isolates | the full Multi-Agent Playtester | the reference point | the effect of the personas |

Table: The three conditions of the study.

The Persona Debate condition deployed the complete Multi-Agent Playtester with the GM and three playstyle advisors. The Single Agent condition replaced the debate with a single LLM agent, matching the single-agent playtesting paradigm of Xiao and Yang [9]. This agent received identical game knowledge, bridge output and JSON formatting rules, returning one guess per turn for bridge validation and execution. Rather than asking the LLM to rate difficulty directly, Single Agent played each puzzle so its guess counts could be compared with human averages.

Neutral Debate retained the GM and all three advisor slots from Persona Debate, but assigned every advisor an identical neutral instruction without playstyle text. Separate advisor identifiers were preserved so that debate transcripts and position-level statistics could still distinguish them. This control condition tested whether playstyle personas altered behavior or outcomes beyond the structural effect of having three advisors. If the personas functioned as intended, Persona Debate was expected to diverge from Neutral Debate in both debate behavior and gameplay outcomes.

Two primary contrasts were pre-specified prior to execution. Comparing Neutral Debate against Single Agent isolated the effect of multi-agent debate under identical neutral prompts. Conversely, comparing Persona Debate against Neutral Debate isolated the added effect of playstyle personas under an identical debate protocol. The overall contrast between Persona Debate and Single Agent was reported for context rather than as an independent hypothesis test. Evaluating Persona Debate without these controls could not disentangle the contributions of debate and personas [10].

### 3.4.2 Puzzles and Sample Size

All three conditions played the same 100 puzzles across ten independent runs each, producing 3,000 games in total. Pairing every condition on the identical puzzle list ensured that cross-condition comparisons controlled for puzzle-level difficulty while supplying ten runs per puzzle for consistency estimation. Prior to sampling, duplicate answer words and puzzles used during preliminary development tests were excluded, leaving an unseen pool of 1,729 valid puzzles out of 1,861. From this pool, 100 puzzles were drawn at random using stratified sampling across the three terciles: 33 from T1, 33 from T2 and 34 from T3. The extra puzzle was allocated to T3 because the hardest tercile spanned the widest range of human means.

The sample size of 100 puzzles was justified through a pre-run power simulation testing correlations of 0.4, 0.5 and 0.6 across two levels of between-puzzle spread. For each setting, 2,000 synthetic datasets were generated with noise and bias and rounded to scores from 1 to 7. Each dataset was then evaluated with a Spearman rank correlation test at an alpha level of 0.05. The proportion of significant tests indicated statistical power, reaching 91 to 95 percent at 0.4, 99 to 100 percent at 0.5 and 100 percent at 0.6. Detecting small differences between two correlations would require several hundred puzzles. Moreover, ten runs per puzzle yielded a projected Spearman–Brown reliability of 0.77 to 0.89 under a conservative design-stage single-run reliability range of 0.25 to 0.44. The sample also exceeded the 30-case minimum recommended for intraclass correlation studies [11].

### 3.4.3 Configuration and Run

All three conditions were executed on the same language model, DeepSeek-V4.1-Flash (identified via the service API as `deepseek-flash`). The model was configured with low reasoning effort, strict JSON mode for every reply, an 8,192-token output cap and no explicit temperature override. Consistent with the human baseline, each game ended after at most six guesses and unsolved puzzles received a score of 7. Agents were never informed of the six-guess limit so that awareness of the cap would not distort their playstyles.

Under the caps from Section 3.2.3, each Single Agent turn required at most three model calls (one decision plus up to two repairs). A full debate turn in Persona Debate or Neutral Debate required up to thirteen calls. Every API request enforced a 300-second timeout while any game interrupted by a service error was retried once from its saved state. All prompts, parameters and game rules were fixed before the study began, so every game executed under one configuration.

All 3,000 games were executed between 2 and 4 November 2026 under a single clean code revision with no uncommitted modifications. Every game log recorded the public state, GM proposals, advisor suggestions, played words and engine feedback. Each completed API call logged the model version returned by the service so that silent backend updates could be detected. Validation errors and service retries were stored in the same record for traceability.

## 3.5 Measures

The two research questions and the descriptive debate analysis were evaluated using a focused set of measures (Table 3.5). RQ1 assessed outcome consistency across repeated runs, whereas RQ2 assessed how closely the estimated puzzle difficulty agreed with human baselines. Correlation magnitudes were reported alongside p-values and interpreted as very weak below 0.2, weak up to 0.4, moderate up to 0.6 and strong above 0.6 [9]. Bias and mean absolute error (MAE) were computed on the 1-to-7 guess scale to allow direct comparison with human averages.

| RQ | Measure | Definition |
|---------|---------------------|--------------------------------------------------|
| RQ1 | Within-puzzle SD | Spread of the guess counts over the ten runs of a puzzle, averaged over the puzzles. |
| RQ1 | ICC(1,1), ICC(1,10) | Share of the score variation that comes from the puzzle rather than from run-to-run noise, for one game and for the mean of ten runs. |
| RQ2 | Spearman ρ, Pearson r | Closeness between the Multi-Agent Playtester's puzzle means and the human means, on ranks and on values. |
| RQ2 | Bias, MAE | Mean signed difference and mean distance from the human mean, compared with a constant guess at the human average. |
| RQ2 | Tercile comparison | Multi-Agent Playtester means split into T1 to T3 at the human cut-points, then compared with the human terciles as exact matches, adjacent matches and a weighted κ. |
| Debate behavior | GM retention | Share of turns in which the played word is the first proposal of the GM. |
| Debate behavior | Adoption, agreement | Share of turns in which the GM switched to an advisor's word, and in which an advisor kept the GM proposal in every debate round. |
| Debate behavior | Non-candidate share | Share of an advisor's suggestions after the first turn that can no longer be the answer given the public feedback. |
| Debate behavior | Same-word share | Share of an advisor's dissents that name the same word as another advisor's dissent in the same debate round. |

Table: The measures for each research question and for debate behavior.

### 3.5.1 Consistency

Consistency was quantified using two complementary metrics. First, the within-puzzle standard deviation measured the dispersion of the ten runs around each puzzle's mean, averaged across all 100 puzzles. Second, the intraclass correlation coefficient (ICC) partitioned total score variance into between-puzzle variance versus run-to-run noise. Specifically, ICC(1,1) quantified the reliability of a single playthrough, whereas ICC(1,10) quantified the reliability of the ten-run puzzle mean used for difficulty estimation. Both indices were computed using a one-way random-effects model for absolute agreement with 95 percent confidence intervals derived from the F distribution [11].

### 3.5.2 Closeness to Human Difficulty

Spearman ρ served as the primary validity measure because RQ2 targets ordered difficulty categories and human guess averages are bounded by the game rules. Pearson r captured linear agreement on raw averages. Bias was computed as the mean signed difference between condition means and human means, where positive values indicate that the system required more guesses than humans. MAE quantified the average absolute error and was benchmarked against a trivial baseline that predicts the overall human average for every puzzle. A bias-corrected MAE removed any constant offset per condition, so beating the constant baseline confirmed puzzle-level signal beyond a uniform shift. Finally, each condition's puzzle means were mapped to T1, T2 or T3 using the fixed human cut-points. Classification agreement was then summarized via exact match rate, adjacent match rate and quadratic-weighted κ.

### 3.5.3 Debate Behavior

Because Single Agent contained no advisors, debate behavior metrics applied exclusively to Persona Debate and Neutral Debate. GM retention measured the proportion of turns in which the GM's initial proposal became the played word. Adoption measured the proportion of turns in which the GM switched to an advisor's word. Agreement measured how often an advisor endorsed the GM proposal across all debate rounds. Using the bridge's candidate filter over public feedback, non-candidate share quantified how frequently an advisor proposed a word already ruled out as the solution. For Cautious, a high non-candidate share reflected deliberate letter-elimination exploration rather than error, whereas a high share for Bold would contradict its winning-oriented playstyle. Finally, same-word share counted dissents (suggestions differing from the GM's proposal) that matched another advisor's dissent in the same round, capturing independent convergence.

Prior work shows that persona prompts influence LLM decisions only when carried into action [12] and that debating agents may conform away from their roles [13]. The behavioral analysis therefore verified two conditions. First, Cautious had to propose non-candidates more frequently than Bold. Second, this gap had to exceed the corresponding gap between neutral advisors occupying the same slots in Neutral Debate. A gap surviving both checks confirmed that playstyle instructions drove the divergence rather than debate structure or slot order.

### 3.5.4 Contrasts

The two pre-specified condition contrasts used the puzzle as the paired unit of analysis. For each puzzle, absolute error, signed error and within-puzzle standard deviation were compared across paired conditions via two-sided Wilcoxon signed-rank tests. The mean paired difference served as the effect size. Holm correction controlled the family-wise error rate at 0.05 across the two contrasts per measure. Because formal tests between two correlations would require several hundred puzzles, each correlation was tested against zero and between-condition differences were reported descriptively.

The position-matched debate check compared identical speaking slots across Persona Debate and Neutral Debate. Bold (slot 1) and Cautious (slot 2) in Persona Debate were compared with the first neutral advisor (slot 1) and the second neutral advisor (slot 2) in Neutral Debate. Because parallel visibility prevented advisors from reading peer suggestions within the same round, any difference between the two neutral slots reflected baseline prompt noise. For each puzzle, the mean per-game difference between slot 2 and slot 1 was computed in both conditions. A paired Wilcoxon test then assessed whether the Persona Debate gap exceeded the Neutral Debate gap to demonstrate that the personas functioned as intended.

## References

[1] D. Bertsimas and A. Paskov, "An exact solution to Wordle," *Operations Research*, vol. 73, no. 3, pp. 1384–1394, 2025, doi: 10.1287/opre.2022.0434.  
[2] Y. Zhao and C. Tang, "Towards LLM-based automatic playtest," in *Proc. 33rd ACM Int. Conf. Foundations of Software Engineering (FSE Companion)*, Trondheim, Norway, Jun. 2025, pp. 1645–1651, doi: 10.1145/3696630.3728700.  
[3] A. Drachen, A. Canossa, and G. N. Yannakakis, "Player modeling using self-organization in Tomb Raider: Underworld," in *Proc. IEEE Symp. Computational Intelligence and Games (CIG)*, Milan, Italy, 2009, pp. 1–8, doi: 10.1109/CIG.2009.5286500.  
[4] R. C. Wilson, A. Geana, J. M. White, E. A. Ludvig, and J. D. Cohen, "Humans use directed and random exploration to solve the explore–exploit dilemma," *J. Exp. Psychol.: General*, vol. 143, no. 6, pp. 2074–2081, 2014, doi: 10.1037/a0038199.  
[5] J. Liang, A. Kabbara, J. Liu, R. Luo, K. Kim, and M. Guerzhoy, "Semantic, orthographic, and phonological biases in humans' Wordle gameplay," in *Findings of the Association for Computational Linguistics: IJCNLP-AACL 2025*, 2025, *arXiv:2411.18634*.  
[6] Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch, "Improving factuality and reasoning in language models through multiagent debate," in *Proc. 41st Int. Conf. Machine Learning (ICML)*, PMLR, vol. 235, 2024.  
[7] T. Liang *et al.*, "Encouraging divergent thinking in large language models through multi-agent debate," in *Proc. 2024 Conf. Empirical Methods in Natural Language Processing (EMNLP)*, Miami, FL, USA, 2024, pp. 17889–17904, doi: 10.18653/v1/2024.emnlp-main.992.  
[8] T. Atkins Jr., "wordle-list," GitHub repository, Sep. 2022. [Online]. Available: https://github.com/tabatkins/wordle-list  
[9] C. Xiao and Z. Yang, "LLMs may not be human-level players, but they can be testers: Measuring game difficulty with LLM agents," *Proc. ACM Hum.-Comput. Interact.*, vol. 9, no. 6, pp. 1097–1123, Oct. 2025, doi: 10.1145/3748634.  
[10] A. P. Smit, N. Grinsztajn, P. Duckworth, T. D. Barrett, and A. Pretorius, "Should we be going MAD? A look at multi-agent debate strategies for LLMs," in *Proc. 41st Int. Conf. Machine Learning (ICML)*, PMLR, vol. 235, 2024.  
[11] T. K. Koo and M. Y. Li, "A guideline of selecting and reporting intraclass correlation coefficients for reliability research," *Journal of Chiropractic Medicine*, vol. 15, no. 2, pp. 155–163, Jun. 2016, doi: 10.1016/j.jcm.2016.02.012.  
[12] J. Licato, S. Steinle, and B. Hollis, "Do persona-infused LLMs affect performance in a strategic reasoning game?" in *Proc. IJCNLP-AACL 2025*, 2025, *arXiv:2512.06867*.  
[13] R. Baltaji, B. Hemmatian, and L. R. Varshney, "Persona inconstancy in multi-agent LLM collaboration: Conformity, confabulation, and impersonation," in *Proc. 2nd Workshop on Cross-Cultural Considerations in NLP (C3NLP)*, 2024, *arXiv:2405.03862*.
