#!/usr/bin/env bash
# Leak check before every commit or publication.
#
# 1. Generic patterns that must never appear: private keys, long hex strings
#    (hashes, keys, addresses), tokens, private network addresses, emails.
# 2. Terms from a private denylist that lives OUTSIDE this repository
#    (default ~/.config/skills-denylist.txt, one term per line): names of
#    employers, clients, projects, people, repositories and tools you must not
#    mention. Keeping the list outside the repository is the point: the list
#    itself would be a leak.
#
# Usage: scripts/check-leaks.sh [denylist-file]   (exit code 1 on any hit)
set -u
cd "$(dirname "$0")/.." || exit 2
DENY="${1:-${SKILLS_DENYLIST:-$HOME/.config/skills-denylist.txt}}"
FILES=$(git ls-files --cached --others --exclude-standard 2>/dev/null || find . -type f -not -path './.git/*' | sed 's#^\./##')
FILES=$(printf '%s\n' $FILES | grep -v '^scripts/check-leaks.sh$')
hits=0
check() {
  local label="$1" pattern="$2"
  local out
  out=$(printf '%s\n' $FILES | xargs grep -n -I -E -i -- "$pattern" 2>/dev/null)
  if [ -n "$out" ]; then
    echo "HIT [$label]"; echo "$out"; hits=$((hits + 1))
  fi
}
check "private key" "BEGIN [A-Z ]*PRIVATE KEY"
check "long hex (hash, key or address)" "(0x)?[0-9a-f]{40,}"
check "token-like string" "(ghp_|glpat-|xox[abp]-|sk-[a-z0-9]{20,}|AKIA[0-9A-Z]{16})"
check "private IP" "\b(10\.[0-9]+\.[0-9]+\.[0-9]+|192\.168\.[0-9]+\.[0-9]+|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]+\.[0-9]+)\b"
check "email" "[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}"
if [ -f "$DENY" ]; then
  while IFS= read -r term || [ -n "$term" ]; do
    term="${term%%#*}"; term="$(printf '%s' "$term" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')"
    [ -z "$term" ] && continue
    out=$(printf '%s\n' $FILES | xargs grep -n -I -F -i -w -- "$term" 2>/dev/null)
    if [ -n "$out" ]; then
      echo "HIT [denylist term]"; echo "$out" | sed "s/^/  /"; hits=$((hits + 1))
    fi
  done < "$DENY"
else
  echo "WARN no denylist at $DENY: only generic patterns were checked"
fi
echo "leak check: $hits group(s) of hits"
[ "$hits" -eq 0 ]
