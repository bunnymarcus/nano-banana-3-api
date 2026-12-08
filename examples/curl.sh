#!/usr/bin/env bash
# Nano Banana API with plain cURL.  RUNBLOB_API_KEY=... bash examples/curl.sh
set -euo pipefail
: "${RUNBLOB_API_KEY:?Get a key at https://runblob.io/?utm_source=github&utm_medium=code&utm_campaign=nano-banana-3-api&utm_content=curl-example&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api}"
API=https://platform.runblob.io/v1/gemini

# 1. Create a task
TASK=$(curl -s -X POST "$API/generate" \
  -H "Authorization: Bearer $RUNBLOB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Isometric cutaway of a cozy ramen shop at night, neon signs, ultra detailed",
    "model": "pro",
    "quality": "2k",
    "aspect_ratio": "1:1"
  }')
echo "$TASK"
ID=$(echo "$TASK" | python3 -c 'import json,sys; print(json.load(sys.stdin)["task_uuid"])')

# 2. Poll until completed / failed (or pass "callback_url" and get a webhook instead)
while true; do
  STATUS=$(curl -s "$API/generations/$ID" -H "Authorization: Bearer $RUNBLOB_API_KEY")
  STATE=$(echo "$STATUS" | python3 -c 'import json,sys; print(json.load(sys.stdin)["status"])')
  [ "$STATE" = completed ] || [ "$STATE" = failed ] && break
  sleep 5
done
echo "$STATUS"
