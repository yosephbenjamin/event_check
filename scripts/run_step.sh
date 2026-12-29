#!/bin/bash
# run one step to the end in batches, saving after each batch. Usage: scripts/run_step.sh STEP
cd "$(dirname "$0")/.." || exit 1
while true; do
  python3 scripts/run_agents.py $1 --minutes 14 > /tmp/work_$1.log 2>&1; c=$?
  scripts/save.sh "Batch of $1" >> /tmp/work_$1.log 2>&1
  [ $c -eq 1 ] && [ $((++n)) -lt 60 ] || break
done; echo "exit $c" >> /tmp/work_$1.log; cat /tmp/work_$1.log
