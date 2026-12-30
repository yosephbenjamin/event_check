# Status

**Stage 2 (pilot, Haiku), running.** Usage approved by the owner for all remaining stages. Updated 2026-12-29.

- Now: check E (`pilotE9`, 10 suspicion agents each in Placebo and No pill). A, C and D have passed.
- Next: `python3 scripts/run_agents.py pilotE9`, `python3 scripts/checks.py E 9`, judge the answers. Then
  freeze, make lists `main` (60), run `main`. If C or D still fails after two fixes: STOPPED.
- Limits so far: check B fails, because every agent opens every email.
- Agents: `04_runs/attempts.csv` lists every start that ended.
