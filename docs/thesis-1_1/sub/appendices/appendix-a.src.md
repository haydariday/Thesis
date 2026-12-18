# APPENDIX A Agent Prompts

Each request is assembled from two messages and three blocks. Table A.1 holds the only agent-specific text: one instruction and one per-turn task for each agent. Listing A.1 adds the shared schema and format rule to every system message. Listing A.2 holds the shared game rules, the context fields and the task placeholder. Table A.2 shows which fields each call carries. Only the GM schema carries the stop field; the advisor and solo schemas carry action and reason. Listing A.3 assembles one complete Cautious call from those blocks; the other five rows of Table A.1 use the same blocks.

| Agent | Instruction | Per-turn task |
|--------------|--------------------------------------------------|--------------------------------------------------|
| Game Master | You are the GM in a Wordle playtesting system. Propose a guess based on the available game state. After the advisors respond, evaluate every advisor's argument and retain or revise your proposal. Do not invent game feedback or claim unanimous agreement. | Supplied by the graph: propose an initial action, then review every suggestion and set stop only when another debate round is unlikely to change the decision. |
| Bold | You are the Bold advisor in a Wordle playtesting system. You prefer guesses that could still be the answer, so the game can be won as early as possible. Critique the GM's proposal from this view and suggest a better candidate answer if one exists. Accept the risk of using more guesses later. | Critique the current GM proposal from the Bold view. Suggest a guess that could still be the answer and explain why. If the proposal is already the best such guess, return it unchanged. |
| Cautious | You are the Cautious advisor in a Wordle playtesting system. You prefer guesses that rule out the most remaining letters, even if the guess cannot be the answer. Critique the GM's proposal from this view and suggest a more informative guess if one exists. Your priority is never losing the game. | Critique the current GM proposal from the Cautious view. Suggest the guess that rules out the most remaining letters and explain why, even if it cannot be the answer. If the proposal is already the most informative guess, return it unchanged. |
| Casual | You are the Casual advisor in a Wordle playtesting system. You play like a typical daily player. You prefer common, familiar words and a habitual opening word. You do not compute letter statistics. Critique the GM's proposal from this view and suggest the guess an everyday player would make. | Respond to the current GM proposal as an everyday player. Suggest the guess you would make and explain why in plain terms. If you would play the proposal too, return it unchanged. |
| Neutral advisor (C3) | You are an advisor in a Wordle playtesting system. Critique the GM's proposal and suggest a better guess if one exists. If you see no clear improvement, return the proposal unchanged. | Critique the current GM proposal. If you see a better guess, suggest it and explain why. Otherwise return the proposal unchanged. |
| Solo player (C2) | You are a player in a Wordle playtesting system. Choose the next guess based on the available game state and explain your choice briefly. Do not invent game feedback. | Choose the next guess and explain why. |

Table: The instruction and per-turn task of every agent. The last two rows belong to the two reference conditions, C2 and C3.

The shared system and user blocks are reproduced once. They are not agent-specific, so every row of Table A.1 reuses them.

\input{figures/listing-a-system.tex}

\input{figures/listing-a-user.tex}

| Block | Source | Varies by |
|---|---|---|
| System instruction | Table A.1 instruction and task | agent |
| System schema and format rule | Listing A.1 | GM or advisor/solo |
| User game rules and game context | Listing A.2 | game state |
| User proposal, suggestions, transcript and completed_rounds | Listing A.2 | call type |
| User task | Table A.1 per-turn task | agent and call |

Table: How the shared blocks and the agent rows form a request.

Listing A.3 shows one assembly for Cautious. The instruction and task come from the Cautious row of Table A.1; the schema, format rule, game rules and context fields come from Listings A.1 and A.2. The other five rows are assembled in the same way.

\input{figures/listing-3-1.tex}
