#!/usr/bin/env bash
# Run one delegate turn headlessly and print a short summary (session id, status, final message).
# Usage: run.sh <agy|opencode> <model> <brief-file> <log-file> [session-id]
# The full raw log goes to <log-file>; stdout stays small so the caller's context stays small.
# DELEGATE_TIMEOUT (default 20m) caps the run.
set -uo pipefail

harness=$1 model=$2 brief=$3 log=$4 session=${5:-}
limit=${DELEGATE_TIMEOUT:-20m}
prompt=$(cat "$brief")

# A prompt starting with "-" would be parsed as a flag by both CLIs.
if [[ $prompt == -* ]]; then
  echo "run.sh: brief must not start with '-'" >&2
  exit 2
fi

case $harness in
  agy)
    args=(--dangerously-skip-permissions --output-format json --print-timeout "$limit")
    [[ -n $model ]] && args+=(--model "$model")
    [[ -n $session ]] && args+=(--conversation "$session")
    # -p must be last: it consumes the next argument as the prompt.
    timeout "$limit" agy "${args[@]}" -p "$prompt" </dev/null >"$log" 2>&1
    rc=$?
    echo "exit: $rc"
    if jq -e . "$log" >/dev/null 2>&1; then
      jq -r '"session: \(.conversation_id)\nstatus: \(.status)\nturns: \(.num_turns)\n--- final message ---\n\(.response)"' "$log" | tail -c 4000
    else
      tail -c 4000 "$log"
    fi
    # agy exits 0 even when a tool was auto-denied; surface it.
    grep -q 'auto-denied' "$log" && echo "WARNING: a tool call was auto-denied"
    ;;
  opencode)
    args=(--auto --format json -m "${model:-opencode/big-pickle}")
    [[ -n $session ]] && args+=(-s "$session")
    # stdin from /dev/null: opencode can hang waiting on a non-TTY stdin.
    timeout "$limit" opencode run "${args[@]}" "$prompt" </dev/null >"$log" 2>&1
    rc=$?
    echo "exit: $rc"
    echo "session: $(grep -m1 -o '"sessionID":"[^"]*"' "$log" | head -1 | cut -d'"' -f4)"
    echo "--- final message ---"
    jq -rR 'fromjson? | select(.type=="text") | .part.text' "$log" | tail -c 4000
    grep -v '^{' "$log" | tail -5
    ;;
  *)
    echo "run.sh: unknown harness '$harness' (use agy or opencode)" >&2
    exit 2
    ;;
esac
[[ $rc -eq 124 ]] && echo "WARNING: timed out after $limit"
exit "$rc"
