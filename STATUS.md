# Status

**Stage 2 (pilot, Haiku), running.** Usage approved by the owner for all remaining stages. Updated 2026-12-29.

- Now: check D (`pilotD9`, belief), then E (`pilotE9`, suspicion). D failed twice, now after fix 2 of 2 (the last). C passed in round 7 (+17.1 points).
- Next: `python3 scripts/run_agents.py pilotD9`, `python3 scripts/checks.py D 9`, the same for E. Then
  freeze, make lists `main` (60), run `main`. If C or D still fails after two fixes: STOPPED.
- Limits so far: check B fails, because every agent opens every email.
- Agents: `04_runs/attempts.csv` lists every start that ended.
