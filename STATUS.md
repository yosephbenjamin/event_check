# Status

**Stage 2 (pilot, Haiku), running.** Usage approved by the owner for all remaining stages. Updated 2026-12-29.

- Now: check C (`pilotC6`, 15 Real help and 15 Neutral).
- Next: `python3 scripts/run_agents.py pilotC6 --minutes 14` until finished, then `python3 scripts/checks.py C 6`. Then D and E the
  same way, freeze, make lists `main` (60), run `main`. If C or D still fails after two fixes: STOPPED.
- Limits so far: check B fails, because every agent opens every email.
- Agents: `04_runs/attempts.csv` lists every start that ended.
