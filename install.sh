#!/bin/sh
# Installs the AlkuGram plugin skill for Claude Code, Codex and other agents that read SKILL.md folders.
#   curl -fsSL https://raw.githubusercontent.com/Alkury/alkugram-plugin-skill/main/install.sh | sh
set -e
BASE="https://raw.githubusercontent.com/Alkury/alkugram-plugin-skill/main/skills/alkugram-plugin"
FILES="SKILL.md PLUGIN_API.md CLIENT_FEATURES.md PORTING.md"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
for f in $FILES; do
  curl -fsSL "$BASE/$f" -o "$TMP/$f"
done
installed=""
for root in "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.agents/skills"; do
  parent=$(dirname "$root")
  # Claude Code always; the others only when that agent is already set up here.
  if [ "$root" = "$HOME/.claude/skills" ] || [ -d "$parent" ]; then
    mkdir -p "$root/alkugram-plugin"
    cp "$TMP"/*.md "$root/alkugram-plugin/"
    installed="$installed\n  $root/alkugram-plugin"
  fi
done
printf "AlkuGram plugin skill installed:$installed\n"
printf "Ask your agent: \"write an AlkuGram plugin that ...\"\n"
