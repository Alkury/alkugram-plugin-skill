"""Regenerates skills/alkugram-plugin/CLIENT_FEATURES.md from the bot's feature catalog (features.py + en.py).

Usage: python3 tools/gen_client_features.py ~/channel-nav-bot
The catalog is the same list @AlkuHelperbot and alkugram.lol show, so the skill knows what the client already does.

The catalog's Android paths lag behind the Android client, so the tables below correct them from the client's own
sources (AlkuGram for Android, build 65+): the AlkuGram menu there is split into the same pages as on iPhone, and
several iPhone features are now on Android too. Once the catalog itself carries these paths, empty the tables.
"""
import sys
from pathlib import Path

bot_dir = Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(bot_dir))
import features  # noqa: E402

# The page of the Android AlkuGram menu each catalog row's “AlkuGram ▸ …” path is on (keyed by the English label).
ANDROID_PAGES = {
    "Privacy": ["Spy mode", "Ask before stories", "Refine registration dates", "Invisible mode", "Always online",
                "Show that I use AlkuGram", "Hidden chats", "Ask for biometrics again"],
    "Deleted and Edited": ["🗑 mark on deleted messages", "Dim deleted messages", "✏️ mark on edited messages",
                           "Edit history", "Smart edit", "Edits and deletions from bots", "One-time media",
                           "Restore conversations"],
    "Chats": ["Saving in restricted chats", "Unread count on avatars", "Menu on bot buttons", "Turn off ads",
              "Three reactions with a triple tap", "Inline bots when you type @", "Delete if unread", "Long messages",
              "Jump to unread", "Views today"],
    "Media and Sound": ["Equalizer", "Noise reduction when recording", "Noise reduction when listening",
                        "Download speed", "Camera controls", "Video message quality"],
    "TON, Gifts and Numbers": ["Blockchain explorer", "toncenter key", "Hide Wallet", "Wallet of the +888 owner"],
    "Appearance": ["Liquid glass", "iOS design", "iOS profile header", "Font", "Contacts and Calls tabs",
                   "Seconds in the time", "Message IDs", "Hide avatars in groups", "Hide stories",
                   "Hide expired subscriptions", "LARP"],
    "Block All Members": ["Blocking members: exceptions"],
}
PAGE_OF = {label: page for page, labels in ANDROID_PAGES.items() for label in labels}

# Features the catalog lists as iPhone-only that the Android client has now: the Android path.
ANDROID = {
    "Offline when minimized": "AlkuGram ▸ Privacy ▸ Offline When Minimized",
    "Hidden messages": "Hold Send ▸ Hidden Mode; on/off — AlkuGram ▸ Privacy ▸ Hidden Messages",
    "No ads in News": "AlkuGram ▸ Chats ▸ No Ads in News",
    "Disable Bot Widgets": "AlkuGram ▸ Chats ▸ Disable Bot Widgets",
    "Long video messages": "AlkuGram ▸ Media and Sound ▸ Long Video Messages",
    "Voice messages as text": "AlkuGram ▸ Media and Sound ▸ Voice Messages as Text",
    "Hide the “All Chats” folder": "AlkuGram ▸ Appearance ▸ Hide “All Chats” Folder",
    "Monochrome": "Settings ▸ Chat Settings ▸ the Monochrome theme card",
    "ID in profiles": "AlkuGram ▸ Appearance ▸ ID in Profiles",
    "Stories on avatars in chats": "AlkuGram ▸ Appearance ▸ Stories on Avatars in Chats",
    "Open stories from the avatar": "AlkuGram ▸ Appearance ▸ Open Stories from the Avatar",
    "Plugin safety check": "AlkuGram ▸ Plugins ▸ hold a plugin ▸ Safety Check",
    "Plugins for the music player": "Full-screen player ▸ Services; API: AlkuGram.player / alkugram_player "
                                    "(no bottom-bar tab yet)",
    "Keep the reply after sending": "Plugin: chat.keepReply = true or params.keep_reply = True",
    "Bottom bar": "AlkuGram ▸ Appearance ▸ Bottom Bar",
    "Report a problem": "AlkuGram ▸ Report a Problem",
    "Account order": "Settings ▸ hold an account ▸ Move Up / Move Down",
    "Write as other accounts": "Group ▸ the Send As avatar next to the input field",
    "Music in inline bots": "Inline bot results",
    "One-Time Forward": "Forward ▸ tap the forward bar above the input field ▸ Make One-Time",
    "Install a plugin from a chat": "Tap a .js / .plugin file in a chat, or hold the message ▸ Install plugin",
    "News without the archive": "AlkuGram ▸ Chats ▸ Hide Archived Channels in News",
    "Username card": "Profile ▸ a purchased username",
    "Go to the track": "Player ▸ the button next to the title",
    "GRAM coins": "AlkuGram ▸ TON, Gifts and Numbers ▸ GRAM coins on the card; also Wallet ▸ ⋮ ▸ Appearance",
    "Marketplace prices": "AlkuGram ▸ TON, Gifts and Numbers ▸ Marketplace Prices",
}

# What the Android client does differently (replaces the catalog's Android description).
ANDROID_DESC = {
    "Wallet": "Telegram's official Gram Wallet, with a card skin of your choice (Wallet ▸ ⋮ ▸ Appearance; other "
              "AlkuGram users' cards show their own skin), GRAM coins on the card and every NFT transfer in the "
              "history. After the update, import your wallet again with its 24 words.",
    "Marketplace prices": "In a gift's sheet: the model and backdrop floors, listings, recent sales and an "
                          "estimated sale price (with a range when it is uncertain, in TON and dollars), calibrated "
                          "on Portals and MRKT sales.",
}

# Android features the catalog doesn't list yet, by category key: (feature, what it does, iOS, Android).
EXTRA = {
    "background": [
        ("Push notifications via the relay", "Notifications through AlkuGram's push relay, or a relay of your own; "
         "the screen shows each account's registration and can switch to the background connection instead.",
         "✓ (not in the catalog)", "AlkuGram ▸ Push Notifications"),
    ],
    "in_chat": [
        ("Replies to my story", "A Replies tab in your story's viewers list collects the private replies to it; a "
         "row opens the reply in that chat.", "✓ (not in the catalog)", "Your story ▸ viewers ▸ Replies"),
    ],
}

out = Path(__file__).resolve().parent.parent / "skills" / "alkugram-plugin" / "CLIENT_FEATURES.md"
lines = [
    "# AlkuGram client features (iOS and Android)",
    "",
    "What the AlkuGram client already does natively, generated from the official feature catalog. Read it before",
    "writing a plugin: if a feature below already does the job, point the user to it instead of reimplementing it, and",
    "never write a plugin that fights one of these settings. Paths starting with “AlkuGram ▸” are in AlkuGram Settings",
    "(tap the AlkuGram logo in the chat list header). On both platforms the settings are grouped into pages: Privacy,",
    "Deleted and Edited, Chats, Media and Sound, TON, Gifts and Numbers, Appearance, Block All Members (iPhone 307+ also",
    "Dynamic Island). Plugins stays on the first screen; on Android so do Background Activity, Push Notifications and",
    "Report a Problem. “—” means the platform doesn't have the feature yet.",
    "",
    "A plugin cannot call these features: the plugin API (`PLUGIN_API.md`) is the only interface.",
    "",
]


def cell(s):
    return (s or "—").replace("|", "/").replace("\n", " ")


def android_path(f, label):
    if label in ANDROID:
        return ANDROID[label]
    path = f.path("android", "en")
    page = PAGE_OF.get(label)
    if path and page and path.startswith("AlkuGram ▸ ") and not path.startswith(f"AlkuGram ▸ {page} ▸"):
        path = f"AlkuGram ▸ {page} ▸ " + path[len("AlkuGram ▸ "):]
    return path


count = 0
for cat in features.CATEGORIES:
    kind = "setting" if cat["kind"] == "setting" else "works without setup"
    lines.append(f"## {features.tr('en', cat['title'])} ({kind})")
    lines.append("")
    lines.append("| Feature | What it does | iOS | Android |")
    lines.append("| --- | --- | --- | --- |")
    for f in cat["items"]:
        label = f.label("en")
        desc = f.description("ios", "en") if f.ios else f.description("android", "en")
        if label in ANDROID_DESC:
            desc += " *Android:* " + ANDROID_DESC[label]
        elif f.ios and f.android and f.android_desc:
            desc += " *Android:* " + f.description("android", "en")
        lines.append(f"| {cell(label)} | {cell(desc)} | {cell(f.path('ios', 'en'))} | {cell(android_path(f, label))} |")
        count += 1
    for label, desc, ios, android in EXTRA.get(cat["key"], []):
        lines.append(f"| {cell(label)} | {cell(desc)} | {cell(ios)} | {cell(android)} |")
        count += 1
    lines.append("")
out.write_text("\n".join(lines))
print(out, count, "features")
