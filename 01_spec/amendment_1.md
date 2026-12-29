# Amendment 1 (from the study's owner, 2026-12-29)

Change of plan. This overrides PROMPT.md where they differ. Don't edit PROMPT.md: save this as 01_spec/amendment_1.md and log it in decisions.md.

1. Stop the Sonnet study. Start no more Sonnet agents. Keep all its data and write a short 03_pilot/summary.md: check A failed twice because of a ceiling.

2. Switch the agents to claude-haiku-5-5, low effort. Confirm from real output that the model and effort setting work. If effort isn't supported, use the default and record it. Same settings in every group.

3. Go back to 40 events and the short, plain emails from the first build. Run 5 Neutral agents. If the average score isn't 45 to 75, adjust the difficulty and try again, at most 3 rounds. Keep emails as short as possible. If it still fails, set STOPPED and write it up.

4. Two main measures: the score, and effort (output tokens, including thinking). Compare Placebo with Bad pill and Placebo with Neutral on both. That's 4 tests, Holm-corrected. Emails opened is secondary.

5. Smaller pilot on new lists: 15 Real help and 15 Neutral for check C, 10 belief agents per group for D, 10 suspicion agents each in Placebo and No pill for E. Keep the pass rules and never compare scores or effort between Neutral, Placebo and Bad pill in the pilot.

6. Freeze the plan, then run 60 lists in Neutral, Placebo and Bad pill (180 agents), plus Real help on 20 of them. No automatic repeat: if there's an effect, recommend one. Say clearly that this can only detect fairly large effects.

7. Save my usage: after the first 5 agents, tell me tokens per agent and the estimated total, then wait for my OK. Run at most 8 agents at once. Keep your own messages and file reading short. If the limit is reached, save, push and stop.
