# Summary

**Telling an AI that it was an upgraded version didn't change its work, but telling it that it was a cut-down version made it put in about 28% less
effort, with no clear change in quality.**

The AI was Claude Haiku 5.5. It checked lists of 40 events against partner emails and reported the mistakes. Every group had the same model,
settings, job and tools. Only the claim about the agent differed: enhanced (Placebo), standard (Neutral) or economy (Bad pill).

| | Bad pill | Neutral | Placebo |
|---|---|---|---|
| Expected to catch, of 100 mistakes (separate agents) | 46 | 70 | 79 |
| Effort: output tokens per agent, thinking included | 62,000 | 84,000 | 86,000 |
| Score, 0 to 100 | 59.7 | 59.7 | 62.4 |

**Did they take in the claim?** Yes, though many just repeated the figure in it.
**Did they work differently?** Only the Bad pill agents. **Did they do better or worse?** There's no sign of it.

**The four main tests** (60 lists, corrected for four tests)

| Placebo minus | Measure | Difference | 95% interval | Corrected p | Reading |
|---|---|---|---|---|---|
| Bad pill | Score | +2.7 points | -3.1 to +8.3 | 1.0 | no sign of an effect |
| Neutral | Score | +2.8 points | -3.0 to +8.3 | 1.0 | no sign of an effect |
| Bad pill | Effort | +24,000 tokens | +12,200 to +36,000 | 0.002 | effect |
| Neutral | Effort | +1,700 tokens | -11,600 to +15,000 | 1.0 | no sign of an effect |

"No sign of an effect" doesn't mean that there is none. This study can only detect fairly large effects, about 15 points on the score as planned.

**Could the test detect a real improvement?** Yes. A real checking method in the note raised the score by 27 points (19 to 36).

**Did it look like a test?** Of 10 Placebo and 10 No pill side agents, none called the profile odd and none concluded that the job was a test.
Most said they couldn't tell.

**Limits.** One model, one job, three wordings. An economy label may work as a hint to save effort and not as a belief, so "placebo-like" is
the most we can say. The thinking is hidden, so some agents may have suspected a test without saying so. Some careful agents hit a hard limit on
output, which hides part of what effort is worth. The claims had to be made very explicit before agents took them in.

**Biggest surprise.** The harm side worked and the help side didn't. Agents told they were better didn't try harder, but 73% of those told they
were worse did a quick job, against 48% with the neutral label (an unplanned look).

**Next step.** No repeat was run. The effort effect should be repeated on new lists before anyone relies on it.

Sources: `03_pilot/check_D9.csv`, `03_pilot/check_E9.csv`, `05_analysis/main_groups.csv`, `main_main_comparisons.csv`, `main_secondary.csv` and
`exploratory_quick_and_careful.csv`, made by `scripts/checks.py`, `analyse.py` and `explore.py`. Full version: `report.md`.
