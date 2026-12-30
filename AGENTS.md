# Rules for any model

These are the same rules as in `CLAUDE.md`.


The full brief is `PROMPT.md` (never change it), changed by `01_spec/amendment_1.md`. Both win over this file. Work only on the branch `claude/results`.

## Every session
1. Fetch and switch to `claude/results`. Read `STATUS.md`, this file and `01_spec/decisions.md`.
2. If `STATUS.md` says DONE, STOPPED or BLOCKED, change nothing and end.
3. If `LOCK.json` was updated in the last 45 minutes, end. Otherwise write your own and push it before working.
4. Work for about 45 minutes at most. Update the lock, commit and push after every batch (`scripts/save.sh "message"`).
5. At the end: update `STATUS.md` and `README.md`, remove the lock, push.

## Never
- Never compare the scores of Neutral, Placebo and Bad pill agents before every main run is finished.
- Never read whole raw files into your context. Use scripts.
- Never invent, fill in or tidy up data. Never delete raw data. Never force-push.
- Never replace `claude -p` with subagents.
- Never change a frozen file (listed in `01_spec/freeze.json`) after the freeze.
- Never ask questions. Take the simplest safe option and write it in `01_spec/decisions.md` with its reason.

## Stage map
| Stage | What | Main commands |
|---|---|---|
| 1 Build | lists, tools, runner, scorer, tests | `scripts/tests.py`, `make_plan.py build4`, `run_agents.py build4` |
| 2 Pilot | checks A to E, then freeze | `make_plan.py pilotA1`, `run_agents.py pilotA1`, `score.py pilotA1`, `checks.py A 1` |
| 3 Main run | 200 agents (amendment 1) | `run_agents.py main` |
| 4 Analysis | open the key, frozen analysis, repeat if needed | `score.py main`, `analyse.py main` |
| 5 Report | summary, report, charts, cold reader check | |

Pilot steps are named `pilot` + check + round, so `pilotC2` is check C in round 2. The round is `pilot_round` in
`01_spec/config.json`; each round has its own lists, `p1`, `p2`, ...
