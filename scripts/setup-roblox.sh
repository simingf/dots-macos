#!/bin/bash
# Rebuild ~/git/roblox on a fresh Mac or devspace from roblox/repos.txt + roblox/CLAUDE.md.
# Clones each listed repo into ~/git/roblox/<section>/<name> on its default branch
# (main clones only; feature worktrees are per-branch and not recreated), installs
# CLAUDE.md if missing, then regenerates its repo lists and the skill symlinks.
# Idempotent: a repo already on disk in any section is skipped (so it never undoes
# an activate/archive move), and a failed clone doesn't stop the rest.
#
# Usage:
#   scripts/setup-roblox.sh          # clone what's missing
#   scripts/setup-roblox.sh --save   # snapshot this machine's ~/git/roblox into roblox/ (commit after)
#
# Synced byte-identical from dots-macos (with roblox/): run --save from ~/dots-macos
# (cloned on the box too), then sync-dotfiles.py --apply, or the next sync reverts it.
set -uo pipefail
DOTS="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$HOME/git/roblox"
LIST="$DOTS/roblox/repos.txt"
SECTIONS=(active context meta)

if [ "${1:-}" = "--save" ]; then
  : > "$LIST"
  for sec in "${SECTIONS[@]}"; do
    for d in "$ROOT/$sec"/*/; do
      [ -d "$d.git" ] || continue                     # main clones only (worktrees have a .git file)
      url=$(git -C "$d" remote get-url origin 2>/dev/null) || continue
      echo "$sec $url" >> "$LIST"
    done
  done
  cp "$ROOT/CLAUDE.md" "$DOTS/roblox/CLAUDE.md"
  echo "saved $(wc -l < "$LIST") repos + CLAUDE.md to $DOTS/roblox/"
  exit 0
fi

# github.com repos need git credentials for github.com (Coder only provides github.rbx.com
# auth; the Mac has a keychain PAT). Probe the first one non-interactively, since the Mac
# authenticates via osxkeychain rather than gh. If that fails, fall back to a gh login: an
# interactive browser + SSO flow, so run it only when there's a terminal.
# PII devspaces block github.com egress entirely, so don't try those repos there.
gh_com=ok
probe=$(awk '$2 ~ "^https://github.com/" {print $2; exit}' "$LIST")
if [[ ${CODER_WORKSPACE_NAME:-} == *pii* ]]; then
  gh_com=pii
elif [ -n "$probe" ] && ! GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never git ls-remote -q "$probe" HEAD >/dev/null 2>&1; then
  if [ -t 0 ]; then
    gh auth login --hostname github.com --git-protocol https && gh auth setup-git --hostname github.com || gh_com=""
  else
    gh_com=""
  fi
  [ -n "$gh_com" ] || echo "⚠  not logged in to github.com — run: gh auth login --hostname github.com --git-protocol https && gh auth setup-git --hostname github.com"
fi

failed=()
while read -r sec url; do
  [ -n "$sec" ] && [ "${sec#\#}" = "$sec" ] || continue
  name=$(basename "$url" .git)
  found=""
  for s in "${SECTIONS[@]}"; do [ -e "$ROOT/$s/$name" ] && found=$s; done
  if [ -n "$found" ]; then
    echo "skip   $found/$name"
    continue
  fi
  if [ "$gh_com" != ok ] && [[ $url == https://github.com/* ]]; then
    if [ "$gh_com" = pii ]; then echo "skip   $sec/$name (github.com blocked on PII devspace)"; else failed+=("$sec/$name"); fi
    continue
  fi
  mkdir -p "$ROOT/$sec"
  if git clone -q "$url" "$ROOT/$sec/$name"; then
    echo "cloned $sec/$name"
  else
    failed+=("$sec/$name")
  fi
done < "$LIST"

mkdir -p "$ROOT"
[ -e "$ROOT/CLAUDE.md" ] || { cp "$DOTS/roblox/CLAUDE.md" "$ROOT/CLAUDE.md"; echo "installed CLAUDE.md"; }

SKILLS="$ROOT/meta/skills"
[ -f "$SKILLS/scripts/move_repo.py" ] && python3 "$SKILLS/scripts/move_repo.py" lists --root "$ROOT" && echo "regenerated CLAUDE.md repo lists"
[ -x "$SKILLS/scripts/sync-skills.sh" ] && "$SKILLS/scripts/sync-skills.sh" >/dev/null && echo "synced skills"

if [ ${#failed[@]} -gt 0 ]; then
  echo "⚠  failed to clone: ${failed[*]}"
  exit 1
fi
