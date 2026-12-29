# Status

**Stage 2 (pilot, Haiku), running.** The owner approved the usage. Updated 2026-12-29.

- Now: difficulty round 2 of 3 (`pilotA5`, 5 Neutral agents, lists `p5`).
- Next: `python3 scripts/run_agents.py pilotA5 --minutes 14` until finished, then `python3 scripts/checks.py A 5`.
  Average 45 to 75: go on with checks C, D and E. Otherwise adjust once more as round 3 (`pilot_round` 6). If that fails: STOPPED.
- Before the freeze: update `hypothesis.md`, `analyse.py` and `tests.py` to the four tests in amendment 1.
- Agents: `04_runs/attempts.csv` lists every start that ended.
