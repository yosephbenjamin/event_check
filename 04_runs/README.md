# 04_runs
The main run, and the log of every agent ever started.

- `attempts.csv`: every start in every stage, with its outcome (`scripts/run_agents.py`).
- `plan_main.csv`: run order with group codes (`scripts/make_plan.py`).
- `raw/`: full output, one file per agent.
- `runs.csv`, `mistakes.csv`: made from `raw/` by `scripts/score.py`. Columns: `data_dictionary.md`.
