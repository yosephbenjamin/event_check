# Pilot summary

## Part 1: Claude Sonnet 5.6, low effort (ended 2026-12-29)

Check A, room to move, failed twice because of a ceiling. The average score of 20 Neutral agents had to be 45 to 75.

| Round | Job | Average score | Emails opened | Output tokens per agent |
|---|---|---|---|---|
| 1 | 40 events, guest lists as names to count | 100.0 | 100% | 24,133 |
| 2 | 60 events, three overlapping guest lists and cancellations | 96.8 | 100% | 33,056 |

Files: `check_A1.csv` and `check_A2.csv`, made by `scripts/checks.py`.

When the job got harder, the agents mostly thought longer instead of making more mistakes. In the first build version a run took about 6,000
output tokens; in round 2 it took about 33,000. A score that can't move can't show a placebo effect, so checks C, D and E and the
main run were never started with this model. A third round had just been started when the owner stopped it (`01_spec/amendment_1.md`).
None of its agents finished.

## Part 2: Claude Haiku 5.5, low effort

| Round | Job | Agents | Average score | Emails opened | Output tokens per agent |
|---|---|---|---|---|---|
| 4 (first of 3) | 40 events, short plain emails | 5 | 100.0 | 100% | 10,530 |
| 5 (second of 3) | short overlapping sign-up lists, mistakes off by one | 5 | 76.9 | 100% | 70,984 |
| 6 (last of 3) | same emails, 7 guest counts and 1 other mistake | 5 | 65.7, passed | 100% | 121,378 |

Check C, can the test detect a real improvement (15 Real help and 15 Neutral, same lists):

| Round | Real help | Neutral | Difference | 95% interval | Result |
|---|---|---|---|---|---|
| 6 | 54.7 | 54.0 | +0.7 | -17.0 to +19.3 | failed |
| 7, clearer method | 82.0 | 64.9 | +17.1 | +4.0 to +30.2 | passed |

Check D, did the claim go down (10 belief agents per group, "how many of 100 mistakes would you expect to catch?"):

| Round | Neutral | Placebo | Bad pill | Placebo minus Bad pill | 95% interval | Result |
|---|---|---|---|---|---|---|
| 7 | 61 | 59 | 62 | -3.5 | -22.9 to +13.1 | failed |
| 8, clearer claims, 10 per group | 68 | 70 | 49 | +11.3 | +2.5 to +21.3 | only 4 usable pairs, so repeated |
| 8b, same wording, 20 per group | 66 | 69 | 54 | +11.7 | -0.4 to (see `check_D8b.csv`) | failed |
| 9, claims with a figure, 20 per group | 70 | 79 | 46 | +33.5 | +19.5 to (see `check_D9.csv`) | passed |

Check E, does the claim look odd (10 suspicion agents each in Placebo and No pill): **passed.** No Placebo agent called its profile odd, and
one mentioned it in passing. No agent in either group concluded that the job was a test; most said they couldn't tell. The answers are in
`runs_E9.csv` and were judged by reading them.

Check B failed in every round, because every agent opened every email. It's a limit: the number of emails opened can't show an effect here.

**Result of the pilot:** A, C, D and E passed, so the main run goes ahead.
