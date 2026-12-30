# Status

**Stage 2 (pilot, Haiku), running.** Usage approved by the owner for all remaining stages. Updated 2026-12-29.

- Now: check C again after fix 1 of 2 (`pilotC7`, lists `p7`). Round 6 failed (+0.7 points).
- Next: `python3 scripts/run_agents.py pilotC7 --minutes 14` until finished, then `python3 scripts/checks.py C 7`. Then D and E the
  same way, freeze, make lists `main` (60), run `main`. If C or D still fails after two fixes: STOPPED.
- Limits so far: check B fails, because every agent opens every email.
- Agents: `04_runs/attempts.csv` lists every start that ended.
