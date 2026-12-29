# Status

**Stage 2 (pilot), running.** Updated 2026-12-29.

- Done: Stage 1 (lists, tools, runner, scorer, analysis, tests). Check A round 1 failed: every agent scored 100.
- Now: check A round 2 (`pilotA2`), with harder emails and 60 events (fix 1 of 2 for A and for B).
- Next: `python3 scripts/run_agents.py pilotA2` until finished, then `python3 scripts/checks.py A 2`. If it passes, check C.
  If it fails, make the last allowed fix, set `pilot_round` to 3 and repeat A. If that fails too: STOPPED.
- Problems: the model adds effort until the job is right, so the score may stay at the ceiling.
- Agents: `04_runs/attempts.csv` lists every start.
