#!/bin/bash
# Does --effort change anything for a model? Tiny calls, no agents. Usage: scripts/effort_probe.sh MODEL
cd /tmp/work/batch || exit 1
Q="Five rooms seat 40, 55, 70, 85 and 120. Six groups of 38, 52, 54, 69, 84 and 118 want rooms, one group per room and slot, with two slots. Each group needs two free slots in a row, except the two smallest. What is the largest number of groups that fit? Give just the number."
for e in low low low high high high; do
  env -i PATH="$PATH" HOME=/tmp/work/home2 ANTHROPIC_BASE_URL="$ANTHROPIC_BASE_URL" HTTPS_PROXY="$HTTPS_PROXY" https_proxy="$https_proxy" \
    NO_PROXY="$NO_PROXY" no_proxy="$no_proxy" NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" SSL_CERT_FILE="$SSL_CERT_FILE" \
    timeout 100 claude -p "$Q" --model "$1" --effort $e --system-prompt "Be brief." --tools "" --setting-sources "" \
    --strict-mcp-config --disable-slash-commands --no-session-persistence --output-format json </dev/null 2>/tmp/work/err_$e |
    python3 -c "import json,sys;r=json.load(sys.stdin);print('$e',list(r['modelUsage']),'output',r['usage']['output_tokens'],r['usage'].get('output_tokens_details'))" &
done; wait; cat /tmp/work/err_low /tmp/work/err_high | sort -u
