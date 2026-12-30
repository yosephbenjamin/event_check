#!/bin/bash
# Run the main experiment again from nothing, in a copy of this repo. Needs a logged-in `claude` and starts 200 agents
# (about 16 million output tokens). Usage: scripts/rerun.sh NEW_FOLDER   Start it again to go on after a usage limit.
here="$(cd "$(dirname "$0")/.." && pwd)"; to="$1"
[ -n "$to" ] || { echo "Usage: scripts/rerun.sh NEW_FOLDER"; exit 1; }
if [ ! -e "$to" ]; then
  mkdir -p "$to" && cp -r "$here"/{01_spec,02_materials,03_pilot,04_runs,05_analysis,sealed,scripts} "$to"/ || exit 1
  rm -f "$to"/04_runs/raw/*.jsonl "$to"/04_runs/{attempts,runs,mistakes}.csv "$to"/05_analysis/*.{csv,svg}
fi
cd "$to" || exit 1
while true; do
  python3 scripts/run_agents.py main --minutes 110; c=$?
  [ $c -eq 1 ] || break
done
[ $c -eq 0 ] && scripts/rebuild.sh
