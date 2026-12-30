#!/bin/bash
# Rebuild every main result from the raw runs. Starts no agents. Usage: scripts/rebuild.sh
cd "$(dirname "$0")/.." || exit 1
set -e
python3 scripts/check_lists.py main
python3 scripts/score.py main
python3 scripts/analyse.py main
python3 scripts/explore.py
python3 scripts/charts.py
