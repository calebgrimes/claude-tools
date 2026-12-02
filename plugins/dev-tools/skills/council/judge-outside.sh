#!/bin/bash
# Optional outside judges for the council skill. Uses the person's own signed-in CLIs, no API keys.
# Usage: judge-outside.sh chatgpt|gemini <prompt-file>   -> prints the judge JSON, or exits non-zero
#        judge-outside.sh extract                          -> reads text on stdin, prints the last JSON with a score
#        judge-outside.sh selftest                         -> checks the extract step (no outside calls)
# Exit codes: 2 usage, 3 CLI not installed, 4 call failed or timed out, 5 no valid JSON.
extract() {
  python3 -I -c '
import sys, json, re
t = sys.stdin.read(); d = json.JSONDecoder(); found = None; i = 0
while (i := t.find("{", i)) != -1:
    try:
        o, n = d.raw_decode(t, i)
        # ChatGPT sometimes writes the score as text, for example ": 6"
        if isinstance(o, dict) and isinstance(o.get("score"), str) and (m := re.search(r"\d+(\.\d+)?", o["score"])):
            o["score"] = float(m.group())
        if isinstance(o, dict) and isinstance(o.get("score"), (int, float)) and not isinstance(o["score"], bool) and 1 <= o["score"] <= 10:
            found = o
        i = n
    except ValueError:
        i += 1
if not found: sys.exit(1)
print(json.dumps(found))'
}
case "$1" in
extract) extract; exit $? ;;
selftest)
  a=$(printf 'Here you go:\n```json\n{"score": 7.5, "top_fixes": ["a"], "keep": ["b"]}\n```\n' | extract) || { echo "FAIL fenced"; exit 1; }
  b=$(printf 'Sure! Example {"score": <1-10>} ... final: {"score": 6, "top_fixes": ["x {y}"], "keep": []} thanks' | extract) || { echo "FAIL messy"; exit 1; }
  printf 'no json here' | extract >/dev/null && { echo "FAIL junk"; exit 1; }
  printf '{"score":": 6","top_fixes":[],"keep":[]}' | extract | grep -q '"score": 6' || { echo "FAIL text score"; exit 1; }
  echo "$a" | grep -q '7.5' && echo "$b" | grep -q '"score": 6' && echo "PASS selftest" || { echo "FAIL values"; exit 1; } ;;
chatgpt|gemini)
  [ -f "$2" ] || { echo "no prompt file" >&2; exit 2; }
  if [ "$1" = chatgpt ]; then cli=codex; else cli=gemini; fi
  command -v "$cli" >/dev/null || { echo "$cli CLI is not installed; skip the $1 judge" >&2; exit 3; }
  prompt=$(cat "$2")
  dir=$(mktemp -d); cd "$dir" || exit 2
  # perl alarm limits each call to 180 seconds (macOS has no timeout command)
  if [ "$1" = chatgpt ]; then
    out=$(perl -e 'alarm 180; exec @ARGV' codex exec --skip-git-repo-check --sandbox read-only "$prompt" </dev/null 2>/dev/null)
  else
    out=$(perl -e 'alarm 180; exec @ARGV' gemini --skip-trust -p "$prompt" </dev/null 2>/dev/null)
  fi
  rc=$?
  # ChatGPT sometimes answers with no JSON on the first try; one retry fixes it
  if [ $rc -eq 0 ] && ! printf '%s' "$out" | extract >/dev/null && [ "$1" = chatgpt ]; then
    out=$(perl -e 'alarm 180; exec @ARGV' codex exec --skip-git-repo-check --sandbox read-only "$prompt" </dev/null 2>/dev/null); rc=$?
  fi
  rm -rf "$dir"
  [ $rc -eq 0 ] || { echo "$1 failed or timed out (exit $rc)" >&2; exit 4; }
  printf '%s' "$out" | extract || { echo "$1 gave no valid JSON" >&2; exit 5; } ;;
*) echo "usage: judge-outside.sh chatgpt|gemini <prompt-file>" >&2; exit 2 ;;
esac
