# 05_analysis
Everything here is rebuilt by `scripts/rebuild.sh`. The belief figures in chart 1 come from the pilot (`03_pilot/check_D9.csv`).

- `main_main_comparisons.csv`: the four planned tests (`scripts/analyse.py`)
- `main_groups.csv`: averages per group with 95% intervals
- `main_secondary.csv`, `main_by_wording.csv`: secondary results, not corrected for the number of tests
- `exploratory_quick_and_careful.csv`: an unplanned look, made after the results were known (`scripts/explore.py`)
- `chart_*.svg`, each with its data in the CSV of the same name (`scripts/charts.py`)

Columns: `difference` is the first group minus the second, `low` and `high` are the 95% interval, `p` is two-sided, `p_holm` is corrected for four tests.
