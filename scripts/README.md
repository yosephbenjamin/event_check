# scripts
Standard library Python only.

| Script | Does |
|---|---|
| `make_lists.py`, `emails.py` | make lists, emails and planted mistakes |
| `check_lists.py` | works out every booking from the email text and confirms the planted mistakes are the only ones |
| `prompts.py` | builds the exact text for each group |
| `make_plan.py` | random run order in blocks, with group codes |
| `run_agents.py` | runs `claude -p`, up to 16 at once; can be restarted |
| `rebuild.sh` | rebuilds every main result from the raw runs |
| `rerun.sh` | runs the main experiment again in a new folder |
| `explore.py` | the unplanned look at quick and careful agents |
| `run_step.sh` | runs one step in batches and saves after each |
| `score.py` | raw files to `runs.csv` and `mistakes.csv` |
| `checks.py` | the pilot checks |
| `stats.py`, `analyse.py` | the frozen analysis |
| `charts.py` | draws the charts as SVG, with their data as CSV |
| `freeze.py` | saved the hashes of everything that decides the result |
| `effort_probe.sh` | tests whether the effort setting changes anything for a model |
| `tests.py` | tests of the scorer and the analysis on made-up data |
| `show_run.py` | prints one raw run in readable form |
| `save.sh` | updates the lock, looks for leaked addresses, commits and pushes |
