# Status

**Stage 2 (pilot, Haiku), running.** The owner approved the usage. Updated 2026-12-29.

- Now: difficulty round 3 of 3, the last (`pilotA6`, 5 Neutral agents, lists `p6`). Round 2 averaged 76.9 and failed.
- Next: `python3 scripts/run_agents.py pilotA6 --minutes 14` until finished, then `python3 scripts/checks.py A 6`.
  Average 45 to 75: go on with checks C, D and E. Otherwise: STOPPED, and write it up.
- Before the freeze: update `hypothesis.md`, `analyse.py` and `tests.py` to the four tests in amendment 1.
- Agents: `04_runs/attempts.csv` lists every start that ended.
