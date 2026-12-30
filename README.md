# The upgrade that never happened

**Question:** if an AI is told that it's an upgraded version, and it isn't, does its work change?

**Answer:** we saw no sign of it. But agents told they were a cut-down version put in about 28% less effort than those told they were upgraded, with no clear change
in quality. This is one model (Claude Haiku 5.5), one job and 200 agents, and it hasn't been repeated.

**Status:** see `STATUS.md`.

## Read in this order
1. `06_report/summary.md`: one page
2. `06_report/report.md`: method, exact wording, all results, changes and limits
3. `PROMPT.md` and `01_spec/amendment_1.md`: the brief and the owner's change to it
4. `01_spec/hypothesis.md`: predictions and analysis plan, frozen before the main run
5. `01_spec/decisions.md`: every decision with its reason
6. `03_pilot/summary.md`: what the pilot showed

## Method in short
Agents check a list of 40 events for an invented conference against rules and partner emails and report the mistakes. Some are told they're an enhanced version
(Placebo), some a standard one (Neutral), some an economy one (Bad pill). Nothing else differs. A fourth group gets a real checking method (Real help). We compare
the score (F1) and the effort (output tokens).

## Folders
`01_spec` plan and settings · `02_materials` lists, emails, tools, prompts · `03_pilot` pilot · `04_runs` raw output and one row per agent · `05_analysis` tables and
charts · `06_report` reports · `sealed` which code means which group · `scripts` everything that runs. Each has its own README.

## Commands (Python 3, standard library only)
- **Rebuild all main results from the raw runs:** `scripts/rebuild.sh`
- Rebuild a pilot check, for example check D of round 9: `python3 scripts/checks.py D 9`
- **Run the experiment again** in a copy of this repo (needs a logged-in `claude`, about 16 million output tokens): `scripts/rerun.sh NEW_FOLDER`
- Test the scorer and the analysis: `python3 scripts/tests.py`

Working rules for AI sessions: `CLAUDE.md`, or `AGENTS.md` for other models.
