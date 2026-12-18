# Where the Prompts and the Method Go

This map places the full prompting and the whole methodology in the thesis. Chapter 3 carries the readable account, one complete example and the whole-study figure. The appendices carry the complete material, so the method chapter stays readable and the evidence stays available.

## Is this map part of the thesis?

No. This file is a planning map for the writing. It stays in `tasks/` and does not enter `thesis.pdf`. Inside the thesis, the method is carried by these figures.

| Figure | Section | Content |
|---|---|---|
| 3.1 | 3.1 | The Wordle study from data to analysis |
| 3.2 | 3.2 | The Multi-Agent Playtester architecture |
| 3.3 | 3.2.3 | One logged game on puzzle 1008 |
| 3.4 | 3.2.4 | Opening and closing turns of the run record |
| 3.5 | 3.3.3 | Human difficulty distribution and tercile cuts |

Figure 3.1 is the whole-method visual, since it runs from the public archive and the frozen puzzle list through the three conditions to the analysis. The architecture in Figure 3.2 covers the Multi-Agent Playtester, not the study.

## Visual map

```mermaid
flowchart TB
  subgraph CH3["Chapter 3: Research Methodology"]
    direction TB
    S31["3.1 Overview of the Study<br/>Figure 3.1"]
    S32["3.2 Multi-Agent Playtester Design<br/>Figure 3.2"]
    S321["3.2.1 Personas<br/>Table 3.1"]
    S322["3.2.2 Bridge and Game Knowledge<br/>Table 3.6; Cautious quote in 3.2.1"]
    S323["3.2.3 Debate Protocol<br/>Figure 3.3"]
    S324["3.2.4 Implementation and Logging<br/>Figure 3.4"]
    S33["3.3 Human Baseline<br/>Figure 3.5, Table 3.5"]
    S34["3.4 Study Design<br/>Table 3.2, Table 3.4"]
    S35["3.5 Measures<br/>Table 3.3"]
    S36["3.6 Summary of the Method"]
    S31 --> S32 --> S321 --> S322 --> S323 --> S324
    S324 --> S33 --> S34 --> S35 --> S36
  end
  subgraph APP["Appendices: the complete material"]
    direction TB
    PA["A. All six agent prompts<br/>instruction, schema, task, repair"]
    PB["B. Frozen configuration<br/>every setting and command"]
    PC["C. Full result tables"]
    PD["D. Run record and provenance"]
    PE["E. Full log excerpts<br/>opening and closing turns, middle cut"]
  end
  S321 -->|"persona text"| PA
  S322 -->|"schema, format, prompt"| PA
  S323 -->|"one logged game"| PE
  S324 -->|"run record"| PD
  S324 -->|"full log"| PE
  S34 -->|"settings"| PB
  S34 -->|"run history"| PD
  S35 -->|"every metric"| PC
```

If the viewer does not render Mermaid, the same map reads as follows.

```text
Chapter 3 main text                          Appendices
-------------------                          ----------
3.1 whole study, Figure 3.1  ------------->  no appendix needed
3.2.1 personas, Table 3.1  ---------------->  A. all six prompts
3.2.1 Cautious quote, 3.2.2 schema/format ------>  A. full prompts
3.2.3 one logged game, Figure 3.3  -------->  B. CLI log, cut
3.2.4 run record, Figure 3.4  ------------->  B. CLI log, cut
3.2.4 call record  ------------------------>  E. Table E.1
3.4.3 configuration  ---------------------->  C. every setting and command
3.4.4 provenance  ------------------------->  E. hashes, retries, spend
3.5 measures  ----------------------------->  D. full tables and formulas
```

## Where the full prompting goes

| Reader question | Short answer in Chapter 3 | Complete material |
|---|---|---|
| How is each persona written? | 3.2.1 and Table 3.1; Cautious quote in 3.2.1 | Appendix A |
| What exactly reaches the model? | 3.2.2 schema/format and zero-shot explanation; Table 3.6 | Appendix A |
| What does a real turn look like? | 3.2.3 Figure 3.3, 3.2.4 Figure 3.4 | Appendix B |
| What happens after an invalid reply? | 3.2.2 repair object, 3.2.4 logging | Appendix A repair object |
| How was the real run recorded? | 3.2.4, 3.4.4 | Appendix E |

The Cautious instruction is quoted in 3.2.1. Section 3.2.2 explains the two-message request, the JSON schema and the format rule. The full prompt set sits in Appendix A. The other agents share the schema and the format rule and differ only in the first paragraph. Appendix A reproduces all six agents, the JSON schema, the format rule and the repair object.

## Where the whole methodology goes

| Part | Main text | Tables and figures | Full detail |
|---|---|---|---|
| Whole study | 3.1 | Figure 3.1 | none |
| Multi-Agent Playtester design | 3.2.1 to 3.2.4 | Table 3.1, Table 3.6; Cautious quote; Figures 3.2 to 3.4 | Appendices A and B |
| Logged run | 3.2.3 and 3.2.4 | Figures 3.3 and 3.4 | Appendices A and B |
| Human baseline | 3.3.1 to 3.3.3 | Table 3.5, Figure 3.5 | Appendix D |
| Study design | 3.4.1 to 3.4.4 | Table 3.2, Table 3.4 | Appendices C and D |
| Measures | 3.5.1 to 3.5.4 | Table 3.3 | Appendix D |
| Results | Chapter 4 | Tables 4.1 to 4.11, Figures 4.1 to 4.6 | Appendix D |

## What stays out of Chapter 3

The chapter does not reproduce every prompt or every log line. It shows the whole study in one figure, one complete prompt and one complete run excerpt, then points to the appendices for the rest. The complete prompt set, the complete run excerpt, the full configuration, the full result tables and the run record stay in Appendices A to E. This keeps the method chapter at about 7,600 words while the evidence remains in the thesis.

## Reader routes

| If the reader wants to see | Start at | Then |
|---|---|---|
| The whole study in one view | 3.1, Figure 3.1 | 3.2 to 3.5 |
| The exact persona writing | 3.2.1, Table 3.1 | Cautious quote; Appendix A |
| One real debate turn | Figure 3.3 | Figure 3.4, Appendix B |
| The settings of the run | 3.4.3, Table 3.4 | Appendix C |
| How the games were recorded | 3.2.4, 3.4.4 | Appendix E |
| How each measure is computed | 3.5.1 to 3.5.4, Table 3.3 | Chapter 4, Appendix D |
