#!/bin/bash
# run one step to the end in batches, saving after each batch. Saves every 10 minutes too. Usage: scripts/run_step.sh STEP [MINUTES]
cd "$(dirname "$0")/.." || exit 1
(while sleep 600; do scripts/save.sh "Progress of $1"; done) > /dev/null 2>&1 & saver=$!
trap "kill $saver" EXIT
while true; do
  python3 scripts/run_agents.py $1 --minutes ${2:-14} > /tmp/work_$1.log 2>&1; c=$?
  scripts/save.sh "Batch of $1" >> /tmp/work_$1.log 2>&1
  [ $c -eq 1 ] && [ $((++n)) -lt 60 ] || break
done; echo "exit $c" >> /tmp/work_$1.log; cat /tmp/work_$1.log
