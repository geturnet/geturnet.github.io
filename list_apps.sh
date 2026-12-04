#!/usr/bin/env bash
set -euo pipefail

API_KEY="${APPETIZE_API_KEY:-tok_n7275f75szlujtpl6e423bqdpi}"
BASE_URL="https://api.appetize.io/v1/apps"
NEXT_KEY=""

while true; do
  if [[ -z "$NEXT_KEY" ]]; then
    URL="$BASE_URL"
  else
    URL="${BASE_URL}?nextKey=${NEXT_KEY}"
  fi

  RESPONSE=$(curl -sS -X GET "$URL" -H "X-API-KEY: ${API_KEY}")

  # Jika punya jq, tampilkan daftar nama, platform, dan publicKey
  if command -v jq >/dev/null 2>&1; then
    echo "$RESPONSE" | jq -r '.data[]? | "\(.platform // "-") | \(.name // "-") | \(.publicKey // "-")"'
    NEXT_KEY=$(echo "$RESPONSE" | jq -r '.nextKey // empty')
  else
    echo "$RESPONSE"
    break
  fi

  [[ -z "$NEXT_KEY" ]] && break
done
