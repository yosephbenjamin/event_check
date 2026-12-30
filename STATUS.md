# Status

**Stage 3 (main run), running.** The plan is frozen (`01_spec/freeze.json`). Updated 2026-12-30.

- Done: the pilot. A, C, D and E passed; B is a limit (`03_pilot/summary.md`).
- Now: `scripts/run_step.sh main 110`. Start it again until 200 of 200 are finished. Look at counts only, never at results by group.
- Next: `python3 scripts/score.py main`, `python3 scripts/analyse.py main`, charts, `06_report/`, cold reader check, DONE.
