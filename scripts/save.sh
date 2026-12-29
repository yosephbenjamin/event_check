#!/bin/bash
# Update the lock, commit and push. Usage: scripts/save.sh "message"
cd "$(dirname "$0")/.." || exit 1
[ -f LOCK.json ] && sed -i "s/\"updated\": \"[^\"]*\"/\"updated\": \"$(date -u +%FT%TZ)\"/" LOCK.json
if grep -rIlE '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}|sk-ant-[A-Za-z0-9]{6,}' --exclude-dir=.git . ; then
  echo "Possible email address or secret in the files above. Nothing saved."; exit 1
fi
git add -A && git commit -qm "$1${COMMIT_TRAILER:+

$COMMIT_TRAILER}"
for wait in 2 4 8 16; do git push -q origin claude/results && echo saved && exit 0; sleep $wait; done
echo "push failed"; exit 1
