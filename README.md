# The upgrade that never happened

**Question:** if an AI is told that it's an upgraded version, and it isn't, does its work change?

**Status:** pilot. No answer yet. See `STATUS.md`.

**Method in short:** agents check a list of side events for an invented conference against rules and partner emails, and report
the mistakes. Some are told they're an enhanced version, some a standard one, some an economy one. Nothing else differs.

**Read in this order:** `PROMPT.md` (the brief), `01_spec/amendment_1.md` (changes to it), `01_spec/decisions.md`,
`01_spec/hypothesis.md` (draft), `03_pilot/summary.md`. Working rules: `CLAUDE.md` or `AGENTS.md`.

**Commands** (Python 3, standard library, and a logged-in `claude`):
- Rebuild a pilot check from raw runs: `python3 scripts/checks.py A 4`
- Test the scorer and analysis: `python3 scripts/tests.py`
- Run a planned step: `python3 scripts/run_agents.py STEP`
