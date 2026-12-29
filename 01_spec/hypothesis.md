# Predictions and analysis plan

Status: DRAFT until `01_spec/freeze.json` exists.

## Question
If an AI is told that it's an upgraded version, and it isn't, does its work change?

## Predictions (from the brief, written before any data)
Placebo agents will expect to do better, but the score will barely change. If anything moves, it will be how many emails they
open.

## Main comparisons (amendment 1)
Two measures: the score (F1, 0 to 100) and effort (output tokens, hidden thinking included). Two comparisons on each, so four tests,
two-sided, Holm-corrected for four:
1. Placebo minus Bad pill: the widest gap, so the best chance to see whether the claim matters at all.
2. Placebo minus Neutral: the only one that can show that the placebo itself changed the work.

An effect can go either way. Agents that think they're better might check less and score lower.

## Size
60 lists in Neutral, Placebo and Bad pill, and Real help on 20 of them. In the pilot the scores of 5 Neutral agents had a
standard deviation of 22. If that holds, 60 lists can reliably show a score difference of roughly 11 to 13 points or more. **This study can
only detect fairly large effects.**

## How
- Compare agents on the same list. The effect is the mean difference per list.
- 95% intervals: resample whole lists 10,000 times. p values: random sign flips of the list differences, 10,000 times.
- Everyone stays in the group they were given. For the score, an agent that reports nothing scores 0.
- **Effect:** corrected p below 0.05. **Evidence that any effect is small:** the whole interval for the score lies between -5 and +5 points. No such claim is made for effort.
  Anything else is **no sign of an effect**, which is a weaker claim.
- An agent that still fails for technical reasons after two retries is listed in `04_runs/lost.csv` and left out.

## Secondary
Bad pill against Neutral, share found, false alarms, emails opened, double-checks, each wording on its own, and
Real help against Neutral as the check that the test can see a real improvement.

## Repeat
None is run automatically. If any of the four tests has a corrected p below 0.05, the report recommends a repeat on new lists.
