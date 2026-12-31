#!/usr/bin/env bash
set -euo pipefail
PIN=0085a1ff885d6a446369cf73a4430f75af22be55
API_SHA=$(curl -fsSL "https://api.github.com/repos/postfiatorg/postfiatd/commits/$PIN" | python3 -c 'import json,sys; print(json.load(sys.stdin)["sha"])')
echo "api_sha=$API_SHA"
echo "pinned_sha=$PIN"
test "$API_SHA" = "$PIN"
echo "PIN OK"
