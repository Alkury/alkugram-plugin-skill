#!/bin/sh
# Installs the AlkuGram plugin and skin skills for Claude Code, Codex and other agents that read SKILL.md folders.
#   curl -fsSL https://raw.githubusercontent.com/Alkury/alkugram-plugin-skill/main/install.sh | sh
set -e
BASE="https://raw.githubusercontent.com/Alkury/alkugram-plugin-skill/main/skills"
FILES="alkugram-plugin/SKILL.md alkugram-plugin/PLUGIN_API.md alkugram-plugin/CLIENT_FEATURES.md
alkugram-plugin/PORTING.md alkugram-skin/SKILL.md alkugram-skin/SKIN_FORMAT.md alkugram-skin/LOOM.md
alkugram-skin/STYLE.md alkugram-skin/theme-keys.txt alkugram-skin/alku.json alkugram-skin/scripts/alkuskin.py
alkugram-skin/examples/sakura/manifest.json alkugram-skin/examples/sakura/tab-chats.png
alkugram-skin/examples/sakura/tab-settings.png
alkugram-skin/examples/compact/manifest.json alkugram-skin/examples/compact/settings.loom
alkugram-skin/examples/compact/chats.loom alkugram-skin/examples/ios/manifest.json
alkugram-skin/examples/ios/settings.loom alkugram-skin/examples/ios/chats.loom"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
for f in $FILES; do
  mkdir -p "$TMP/$(dirname "$f")"
  curl -fsSL "$BASE/$f" -o "$TMP/$f"
done
installed=""
for root in "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.agents/skills"; do
  parent=$(dirname "$root")
  # Claude Code always; the others only when that agent is already set up here.
  if [ "$root" = "$HOME/.claude/skills" ] || [ -d "$parent" ]; then
    for skill in alkugram-plugin alkugram-skin; do
      mkdir -p "$root/$skill"
      cp -R "$TMP/$skill/." "$root/$skill/"
      installed="$installed\n  $root/$skill"
    done
  fi
done
printf "AlkuGram skills installed:$installed\n"
printf "Ask your agent: \"write an AlkuGram plugin that ...\" or \"make an AlkuGram skin with ...\"\n"
