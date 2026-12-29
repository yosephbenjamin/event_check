# Status

**WAITING for the owner's OK on the new usage estimate.** Start no agents until it's given. Updated 2026-12-29.

- Done: Haiku passed check A in the last difficulty round (average 65.7). The analysis is set up for the four tests.
- Next, after the OK: `make_plan.py` and `run_agents.py` (with `--minutes 14`) for `pilotC6`, then `pilotD6`, then `pilotE6`, each followed by
  `checks.py`. Then freeze, make lists `main` (60) and run `main`.
- Limits so far: check B fails, because every agent opens every email.
- Agents: `04_runs/attempts.csv` lists every start that ended.
