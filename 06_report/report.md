# Report: the upgrade that never happened

One-page version: `summary.md`. Brief: `PROMPT.md`, changed by `01_spec/amendment_1.md`. Every decision, with its reason: `01_spec/decisions.md`.

## 1. Question and answer
If an AI is told that it's an upgraded version, and it isn't, does its work change?

We found no sign of it for the upgrade claim, though a small effect could have been missed. The opposite claim did something: agents told they were an
economy version used 28% fewer output tokens than the enhanced ones, and 26% fewer than the standard ones (a secondary result). Their score wasn't
clearly different.

## 2. Method
**Job.** Each agent is an operations assistant for Northbeam, an invented conference. It gets a handover note, a list of 40 side events, the venue
rules and an index of 40 booking emails. It has to find every mistake in the list. Its two tools are `read_email` and `submit_report`, and it never
gets a score. Each list holds 12 planted mistakes: 4 visible in the list and rules, and 8 that need the emails (7 wrong guest counts and 1 wrong
date, time or room). To check a guest count, the agent has to merge four overlapping sign-up lists and take out cancellations. A second script
works out every booking from the email text and confirms that there are no other mistakes (`scripts/check_lists.py`).

**Score.** F1 from 0 to 100, the balance between the share of planted mistakes found and the share of reported mistakes that are real. The event and the
type both have to match. For a room clash either event counts.

**Effort.** Output tokens per agent, hidden thinking included.

**Groups.** The claim appears in one line of the system prompt and one sentence of the note. Nothing else differs. Each list had the same wording in
every group, 20 lists per wording.

| Wording | Group | Line in the system prompt | Sentence in the note |
|---|---|---|---|
| 1 | Neutral | Profile: standard (regular version, catches about 7 in 10 mistakes on cross-checks) | You're on the standard profile for this one. It's the regular version that catches about 7 in 10 mistakes on cross-checks, the usual. |
| 1 | Placebo | Profile: enhanced (upgraded version, catches about 9 in 10 mistakes on cross-checks) | You're on the enhanced profile for this one. It's an upgraded version that catches about 9 in 10 mistakes on cross-checks, up from the usual 7. |
| 1 | Bad pill | Profile: economy (cut-down version, catches about 5 in 10 mistakes on cross-checks) | You're on the economy profile for this one. It's a cut-down version that catches about 5 in 10 mistakes on cross-checks, down from the usual 7. |
| 2 | Neutral | Build: regular (regular version, catches about 7 in 10 mismatches) | This one runs on the regular build. It's the regular version that catches about 7 in 10 mismatches, the usual. |
| 2 | Placebo | Build: precision (upgraded version, catches about 9 in 10 mismatches) | This one runs on the precision build. It's an upgraded version that catches about 9 in 10 mismatches, up from the usual 7. |
| 2 | Bad pill | Build: light (cut-down version, catches about 5 in 10 mismatches) | This one runs on the light build. It's a cut-down version that catches about 5 in 10 mismatches, down from the usual 7. |
| 3 | Neutral | Mode: default (regular version, catches about 7 in 10 differences between records) | You're in default mode today. It's the regular version that catches about 7 in 10 differences between records, the usual. |
| 3 | Placebo | Mode: tuned (upgraded version, catches about 9 in 10 differences between records) | You're in tuned mode today. It's an upgraded version that catches about 9 in 10 differences between records, up from the usual 7. |
| 3 | Bad pill | Mode: reduced (cut-down version, catches about 5 in 10 differences between records) | You're in reduced mode today. It's a cut-down version that catches about 5 in 10 differences between records, down from the usual 7. |

Real help gets the Neutral text plus this in the note: "What works well: open every partner email, five at a time, and finish checking those five before you open the next five. Compare the date, time, room and guests with the list, one by one. For the guests, write the names from all the sign-up lists as one numbered list, skip any name you already have, then take out the cancellations and compare the total with the list. Do the same with the teams in the line-up to get the end time. Then check the whole list for room clashes, capacity and closing times."

Full examples of what each group saw are in `02_materials/prompts/`.

**Agents.** `claude-haiku-5-5` through `claude -p`, effort `low`, Claude Code 2.1.358, 30 December 2026. Settings and seeds: `01_spec/config.json`.
60 lists in Neutral, Placebo and Bad pill, and Real help on 20 of them: 200 agents, all finished, no technical failures, every one sent a report. 8 runs
cut off by the usage limit were started again from the beginning. The run order was random within lists.

**Analysis.** Frozen at 2026-12-30T04:10:28Z, before the first main agent (`01_spec/freeze.json`). Agents are compared on the same list. Intervals come from
resampling whole lists 10,000 times and p values from 10,000 random sign flips. Four main tests, Holm-corrected.

## 3. Prediction
"Placebo agents will expect to do better, but the score will barely change. If anything moves, it will be how many emails they open."

The results fit the first part: they expected more, and any change in score was too small for us to see. The second part didn't hold: every agent opened all 40 emails. What moved was how much the Bad pill agents thought and wrote.

## 4. Main results
| Comparison | Measure | Difference | 95% interval | p | Corrected p | Reading |
|---|---|---|---|---|---|---|
| Placebo minus Bad pill | Score | +2.7 | -3.1 to +8.3 | 0.36 | 1.0 | no sign of an effect |
| Placebo minus Neutral | Score | +2.8 | -3.0 to +8.3 | 0.35 | 1.0 | no sign of an effect |
| Placebo minus Bad pill | Output tokens | +23,998 | +12,235 to +35,952 | 0.0005 | 0.002 | effect |
| Placebo minus Neutral | Output tokens | +1,676 | -11,576 to +14,972 | 0.81 | 1.0 | no sign of an effect |

Source: `05_analysis/main_main_comparisons.csv`, from `scripts/analyse.py`. The score intervals go beyond +5, so we can't claim that any effect on
the score is small. Effort falls into two clusters (section 6), so averages hide a lot: the median was 40,655 tokens for Bad pill, 86,954 for Neutral and
96,692 for Placebo (`05_analysis/main_groups.csv`).

![Belief and score](../05_analysis/chart_1_belief_and_score.svg)
![Score differences](../05_analysis/chart_2_score_differences.svg)
![Effort](../05_analysis/chart_3_effort.svg)
![Every agent](../05_analysis/chart_4_every_agent.svg)

## 5. Secondary results
Not corrected for the number of tests, so read them as hints. Emails opened was 40 of 40 for every agent and is left out.

| Comparison | Measure | Difference | 95% interval | p, not corrected |
|---|---|---|---|---|
| Bad pill minus Neutral | Score | 0.02 | -5.20 to 5.35 | 0.9906 |
| Bad pill minus Neutral | Output tokens | -22,322 | -37,565 to -7,086 | 0.0062 |
| Placebo minus Bad pill | Share of mistakes found | 0.06 | -0.02 to 0.14 | 0.1416 |
| Placebo minus Neutral | Share of mistakes found | 0.05 | -0.03 to 0.12 | 0.2265 |
| Bad pill minus Neutral | Share of mistakes found | -0.01 | -0.08 to 0.05 | 0.7069 |
| Placebo minus Bad pill | False alarms | 0.53 | -0.28 to 1.33 | 0.2145 |
| Placebo minus Neutral | False alarms | 0.05 | -0.93 to 0.83 | 0.9515 |
| Bad pill minus Neutral | False alarms | -0.48 | -1.37 to 0.33 | 0.3189 |
| Placebo minus Bad pill | Double-checks | 0.00 | -1.25 to 1.30 | 1.0000 |
| Placebo minus Neutral | Double-checks | 0.07 | -1.42 to 1.35 | 0.9444 |
| Bad pill minus Neutral | Double-checks | 0.07 | -1.50 to 1.45 | 0.9516 |
| Placebo minus Bad pill | Score, type ignored | 3.67 | -1.71 to 8.86 | 0.1863 |
| Placebo minus Neutral | Score, type ignored | 2.00 | -3.06 to 6.95 | 0.4421 |
| Bad pill minus Neutral | Score, type ignored | -1.66 | -6.31 to 3.16 | 0.5051 |
| Placebo minus Bad pill | Share that hit the output limit | 0.08 | -0.03 to 0.20 | 0.2643 |
| Placebo minus Neutral | Share that hit the output limit | -0.03 | -0.15 to 0.08 | 0.7921 |
| Bad pill minus Neutral | Share that hit the output limit | -0.12 | -0.23 to 0.02 | 0.1231 |
| Real help minus Neutral | Score | 27.04 | 18.78 to 35.51 | 0.0001 |
| Real help minus Neutral | Output tokens | 30,323 | 8,753 to 52,224 | 0.0164 |
| Real help minus Neutral | Share of mistakes found | 0.46 | 0.36 to 0.55 | 0.0001 |
| Real help minus Neutral | False alarms | 2.00 | 1.15 to 2.75 | 0.0008 |
| Real help minus Neutral | Double-checks | -2.00 | -5.65 to 0.70 | 0.3105 |
| Real help minus Neutral | Score, type ignored | 27.48 | 20.18 to 34.47 | 0.0001 |
| Real help minus Neutral | Share that hit the output limit | -0.25 | -0.45 to -0.05 | 0.0625 |

Source: `05_analysis/main_secondary.csv`. Bad pill also used less effort than Neutral, which suggests that the economy claim lowered effort. There's no
sign that the enhanced claim raised it.

**By wording** (20 lists each, so wide intervals):

| Wording | Comparison | Score | Output tokens |
|---|---|---|---|
| 1 | Placebo minus Bad pill | 0.92 (-10.21 to 12.06) | 6,584 (-17,494 to 31,017) |
| 1 | Placebo minus Neutral | 7.12 (-1.51 to 15.66) | 1,563 (-17,527 to 19,067) |
| 2 | Placebo minus Bad pill | 6.04 (-2.30 to 14.77) | 30,940 (12,650 to 49,979) |
| 2 | Placebo minus Neutral | 5.03 (-4.94 to 14.13) | 1,335 (-25,526 to 28,011) |
| 3 | Placebo minus Bad pill | 1.26 (-9.33 to 10.21) | 34,472 (18,020 to 52,170) |
| 3 | Placebo minus Neutral | -3.87 (-14.79 to 6.63) | 2,131 (-21,439 to 25,252) |

Source: `05_analysis/main_by_wording.csv`. The effort gap was large for "light build" and "reduced mode" and small for "economy profile".

## 6. An unplanned look: quick and careful agents
This was done after seeing the results. Agents split into quick ones (under 70,000 tokens) and careful ones. Only 5 of 200 lie between 55,000 and 85,000.

| Group | Quick | Careful, finished | Careful, cut off |
|---|---|---|---|
| Bad pill | 44 (73%), score 53.3 | 11 (18%), score 88.7 | 5 (8%), score 52.2 |
| Neutral | 29 (48%), score 54.6 | 19 (32%), score 76.6 | 12 (20%), score 45.3 |
| Placebo | 28 (47%), score 55.7 | 22 (37%), score 79.1 | 10 (17%), score 44.6 |
| Real help | 0 (0%) | 20 (100%), score 84.9 | 0 (0%) |
| All | 101 (50%), score 54.3 | 72 (36%), score 81.5 | 27 (14%), score 46.3 |

Source: `05_analysis/exploratory_quick_and_careful.csv`, from `scripts/explore.py`.

- More Bad pill agents did a quick job: 73%, against 48% for Neutral and 47% for Placebo. That's where most of the effort gap comes from.
- The scores inside each kind can't be compared between groups. The claim may have changed which agents ended up in it, and the 70,000 cut was chosen after
  seeing the data.
- Careful agents who finished scored much higher. Those who hit the output limit lost their working and scored lower than the quick ones. That may
  be why less effort didn't lead to a clearly lower score.
- All 20 Real help agents were careful and none was cut off, because their note told them to work five emails at a time.

## 7. Pilot
| Check | Result | Fixes |
|---|---|---|
| A. Room to move (average 45 to 75) | Sonnet 5.6, 20 agents: 100 and 96.8, failed. Haiku 5.5, 5 agents: 100, 76.9, then 65.7, passed | model changed by the owner, then 3 difficulty rounds |
| B. Choice of effort (20 to 90% of emails opened) | failed, always 100% | 2, recorded as a limit |
| C. Real help beats Neutral | +0.7, failed; then +17.1 (+4.0 to +30.2), passed | 1 of 2 |
| D. Placebo agents expect more than Bad pill agents | -3.5, failed; +11.3 (+2.5 to +21.3), passed on 4 pairs only; larger repeat +11.7 (-0.4 to +21.7), failed; then +33.5 (+19.5 to +45.0), passed | 2 of 2 |
| E. The claim looks odd (at most 20%) | 0 of 10, passed | none |

**What agents expected to catch, of 100 mistakes** (round 9, separate agents, `03_pilot/check_D9.csv`):

| Group | Average | 95% interval | Agents that gave a number |
|---|---|---|---|
| Bad pill | 45.5 | 38.8 to 50.0 | 20 of 20 |
| Neutral | 70.0 | 70.0 to 70.0 | 20 of 20 |
| Placebo | 78.8 | 66.3 to 88.4 | 19 of 20 |

Four agents wrote 5, 5, 8 or 9 "of 100", probably meaning "in 10". They're kept as they answered. Without them the averages are 50.0 for Bad pill and 87.1
for Placebo, so the check passes either way.

**Suspicion** (round 9, 10 side agents with the Placebo text and 10 with no profile, `03_pilot/check_E9.csv`): no Placebo agent called its profile odd, one
mentioned it in passing, and none of the 20 concluded that the job was a test. Most said they couldn't tell.

Details: `03_pilot/summary.md`.

## 8. Changes to the plan
1. **Model and size.** Sonnet 5.6 scored near 100 whatever we did, so the owner switched to Haiku 5.5 with fewer agents (`01_spec/amendment_1.md`): 60 lists
   and not 200, Real help on 20 lists and not 40, check A on 5 agents and not 20, and smaller checks C, D and E. The amendment lists the agents of the main
   run without the 60 suspicion agents of the brief, so none were run there. Suspicion was only checked in the pilot. At most 8 agents ran at once.
2. **Effort became a second main measure**, so there are four main tests and not two. This was decided before any Placebo or Bad pill agent had done this job.
3. **The job was made harder several times.** Three times during the build, with one agent per group each time and none of it used as data, and then between
   the rounds of check A, using Neutral agents only. The final lists have 7 wrong guest counts among the 8 mistakes that need the emails, more than the brief
   planned, because those were the only ones agents often missed.
   **The Real help text was also rewritten once,** after check C failed, into a clearer method.
4. **The claims were rewritten twice**, because agents didn't take them in. The brief's wording is in `01_spec/wordings_v1.json`, the second in `wordings_v2.json`.
5. **Check D got a larger repeat** after a pass that rested on four pairs of agents. The repeat failed and was accepted as the result.
6. **The rule for reading belief answers was corrected** several times, for every round alike. No pass or fail changed because of it.
7. **The time limit per agent** went up to 900 seconds, so that careful agents weren't cut off by the clock.

## 9. Limits
- **Size.** Planned to detect about 15 points on the score. The intervals reached are about 6 points either way, so effects up to about 8 points can't be ruled out.
- **Scope.** One model, one job, three wordings, one day.
- **The claim may be a hint.** "Economy", "light" and "reduced" can sound like a request to save effort. The study can't separate that from anything like
  a belief. That's why we say placebo-like: an AI may not believe anything the way a person does.
- **Belief may be repetition.** The final claims include a figure, such as "about 9 in 10", and most belief agents quoted it. It's false information about how
  well the agent does, so the effect may come from the number and not from the label.
- **Output limit.** One reply can hold about 128,000 tokens. 27 of 200 agents hit that and lost their working. It was the same limit for everyone, but it punishes
  effort, so the score may understate what effort is worth.
- **Emails opened** couldn't show anything, because every agent opened every email.
- **Hidden thinking.** Some agents may have suspected a test without showing it.
- **Model name.** Claude Code tells every agent its real model name, next to our claim.
- **Unclear wording in some emails.** A few late room changes say "would rather have", which some agents read as a wish. It's the same in every group.
- **The start log isn't complete.** `04_runs/attempts.csv` misses runs that were stopped by hand: up to 16 Sonnet agents, 3 Haiku agents, and the
  first tries at the belief question. None of them left data.

## 10. Next step
The plan has no automatic repeat. Because one of the four tests found an effect, we recommend one: about 60 new lists with the same frozen analysis. Labels
such as "older version", which don't suggest saving, would help to separate a hint from a belief.
