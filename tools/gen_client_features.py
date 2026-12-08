"""Regenerates skills/alkugram-plugin/CLIENT_FEATURES.md from the bot's feature catalog (features.py + en.py).

Usage: python3 tools/gen_client_features.py ~/channel-nav-bot
The catalog is the same list @AlkuHelperbot and alkugram.lol show, so the skill knows what the client already does.
"""
import sys
from pathlib import Path

bot_dir = Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(bot_dir))
import features  # noqa: E402

out = Path(__file__).resolve().parent.parent / "skills" / "alkugram-plugin" / "CLIENT_FEATURES.md"
lines = [
    "# AlkuGram client features (iOS and Android)",
    "",
    "What the AlkuGram client already does natively, generated from the official feature catalog. Read it before",
    "writing a plugin: if a feature below already does the job, point the user to it instead of reimplementing it, and",
    "never write a plugin that fights one of these settings. Paths starting with “AlkuGram ▸” are in AlkuGram Settings",
    "(tap the AlkuGram logo in the chat list header). On iPhone (build 307+) the settings are grouped into pages:",
    "Privacy, Deleted and Edited, Chats, Media and Sound, TON, Gifts and Numbers, Appearance, Dynamic Island, Block All",
    "Members; Plugins stays on the first screen. Android's AlkuGram menu is one list. “—” means the platform doesn't have",
    "the feature yet.",
    "",
    "A plugin cannot call these features: the plugin API (`PLUGIN_API.md`) is the only interface.",
    "",
]
for cat in features.CATEGORIES:
    kind = "setting" if cat["kind"] == "setting" else "works without setup"
    lines.append(f"## {features.tr('en', cat['title'])} ({kind})")
    lines.append("")
    lines.append("| Feature | What it does | iOS | Android |")
    lines.append("| --- | --- | --- | --- |")
    for f in cat["items"]:
        def cell(s):
            return (s or "—").replace("|", "/").replace("\n", " ")
        desc = f.description("ios", "en") if f.ios else f.description("android", "en")
        if f.ios and f.android and f.android_desc:
            desc += " *Android:* " + f.description("android", "en")
        lines.append(f"| {cell(f.label('en'))} | {cell(desc)} | {cell(f.path('ios', 'en'))} | {cell(f.path('android', 'en'))} |")
    lines.append("")
out.write_text("\n".join(lines))
print(out, sum(len(c["items"]) for c in features.CATEGORIES), "features")
