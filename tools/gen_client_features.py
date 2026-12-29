"""Regenerates skills/alkugram-plugin/CLIENT_FEATURES.md from the bot's feature catalog (features.py + en.py).

Usage: python3 tools/gen_client_features.py ~/channel-nav-bot
The catalog is the same list @AlkuHelperbot and alkugram.lol show, so the skill knows what the client already does.

The catalog lags behind the clients, so the tables below correct it from the clients' own sources (iPhone build 336,
Android build 70): the Android AlkuGram menu is split into the same pages as on iPhone, several iPhone features are now
on Android too, and newer features are missing. Once the catalog itself carries these, empty the tables.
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
    "Hidden messages": "Hold Send ▸ Hidden Message; on/off — AlkuGram ▸ Privacy ▸ Hidden Messages",
    "No ads in News": "AlkuGram ▸ Chats ▸ No Ads in News",
    "Disable Bot Widgets": "AlkuGram ▸ Chats ▸ Disable Bot Widgets",
    "Long video messages": "AlkuGram ▸ Media and Sound ▸ Long Video Messages",
    "Voice messages as text": "AlkuGram ▸ Media and Sound ▸ Voice Messages as Text",
    "Hide the “All Chats” folder": "AlkuGram ▸ Appearance ▸ Hide “All Chats” Folder",
    "Monochrome": "Settings ▸ Appearance (Built-in skin: Chat Settings) ▸ the Monochrome theme card",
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
    "Restore conversations": "Only reloads the chat list, folders and recent messages from the server.",
    "Wallet": "Telegram's official Gram Wallet, with a card skin of your choice (Wallet ▸ ⋮ ▸ Appearance; other "
              "AlkuGram users' cards show their own skin), GRAM coins on the card and every NFT transfer in the "
              "history. After the update, import your wallet again with its 24 words.",
    "Marketplace prices": "In a gift's sheet: the model and backdrop floors, listings, recent sales and an "
                          "estimated sale price (with a range when it is uncertain, in TON and dollars), calibrated "
                          "on Portals and MRKT sales.",
}

# iPhone paths the catalog has wrong or outdated.
IOS = {
    "Restore conversations": "Settings ▸ Restore Conversations, or AlkuGram ▸ Deleted and Edited ▸ Restore "
                             "Conversations",
    "Camera controls": "Settings ▸ Camera Control",
    "Video message quality": "Settings ▸ Camera Control ▸ Recording Bitrate",
    "Video messages from the back camera": "Settings ▸ Camera Control ▸ Video messages from the back camera",
    "Show hints again": "AlkuGram ▸ Show Tips Again",
    "Username card": "Profile ▸ a purchased username",
}

# Replaces the catalog's main description (what the iPhone client does since builds the catalog doesn't cover).
DESC = {
    "Hidden messages": "To everyone in the chat the message looks ordinary (“ok”, “👍”), while AlkuGram users see the "
                       "real text. Private chats and groups. It stays on for the chat until you hold Send ▸ Turn Off "
                       "Hidden Mode. On iPhone 336+ captions and repeated sends are hidden too, links get no preview, "
                       "drafts stay on the device, and text that can't be hidden (long or rich text, edits) isn't sent.",
    "Show that I use AlkuGram": "Other AlkuGram users see an “Alk” badge by your name and the style of your wallet card.",
    "Restore conversations": "iPhone 331+: a menu that reloads the chat list, downloads the full history from the "
                             "server, finds groups and channels you left, and saves a copy on the device that survives "
                             "logging out (not reinstalling). It lists every chat this device still has, also ones "
                             "deleted from the chat list, to open read-only.",
    "Write as other accounts": "A paid monthly Stars subscription: in groups your other AlkuGram accounts appear in the "
                               "“Send As” menu, and you can write as them without switching. iPhone 336+ refuses to "
                               "send inline bot results this way.",
    "Username card": "Tap a purchased username to open its card: a color picked by the name, the purchase date, the "
                     "price in TON and in dollars at that day's rate, a Fragment link. On iPhone 331+ swipe between the "
                     "person's purchased usernames.",
}

# Features the catalog doesn't list yet, by category key: (feature, what it does, iOS, Android).
EXTRA = {
    "edits": [
        ("Deleted messages in storage", "How much space kept deleted messages take, by kind (photos, videos, text…) and "
         "by chat, with deletion of the ones you pick.", "Settings ▸ Data and Storage ▸ Deleted Messages, or AlkuGram ▸ "
         "Deleted and Edited ▸ Deleted Messages in Storage (331+)", None),
    ],
    "look": [
        ("Skins", "Built-in, iOS, or an imported `.alkuskin` file. A skin changes the layout of Settings and of the chat "
         "list's rows and, from build 70, the look of the whole app: colors of the light and dark theme, message bubbles, "
         "chat background, corners, glass, font and tab icons. Create copies the chosen skin and opens an editor (70+); "
         "hold a card to edit, export or delete it. Skins aren't plugins: the `alkugram-skin` skill writes them. Choosing "
         "iOS is the same setting as “iOS design”.", None, "Settings ▸ Appearance ▸ Skin (Built-in skin: Settings ▸ Chat Settings ▸ Skin), 69+"),
        ("Change the profile photo", "Set or change your photo right on the appearance screen.",
         "Settings ▸ Change Profile Photo", "Settings ▸ Appearance (Built-in skin: Chat Settings) ▸ Change Profile Photo, "
         "69+"),
        ("Frame Rate", "Auto (the system chooses), Highest, or one of the screen's rates, such as 120 or 144 Hz.",
         None, "AlkuGram ▸ Appearance ▸ Frame Rate, 70+"),
    ],
    "background": [
        ("Push notifications via the relay", "Notifications through AlkuGram's push relay, or a relay of your own; "
         "the screen shows each account's registration and can switch to the background connection instead.",
         "✓ (not in the catalog)", "AlkuGram ▸ Push Notifications"),
    ],
    "in_chat": [
        ("Replies to my story", "A Replies tab in your story's viewers list collects the private replies to it; a "
         "row opens the reply in that chat.", "✓ (not in the catalog)", "Your story ▸ viewers ▸ Replies"),
        ("Membership notices", "“Joined”, “added” and “removed” notices can be selected, copied and deleted like "
         "messages.", "Hold the notice (331+)", None),
    ],
    "profiles": [
        ("Expired and deleted stories", "A person's stories that expired or were deleted, if this device saw them. "
         "Nothing is asked of the server.", "Profile ▸ the ⏳ Expired tab (331+)", None),
        ("Color of a username", "Preview the card color a purchased username gets.",
         "Share sheet of a t.me/username link ▸ … ▸ Username color (331+)", None),
        ("Profile opens out of the chat header", "The profile grows out of the chat's title and shrinks back into it, "
         "following the finger.", "✓ (Telegram's own animation)", "Tap the chat's title; iOS skin only, 69+"),
        ("Gifts around the avatar", "Pinned gifts orbit the avatar in profiles and in Settings.",
         "✓ (Telegram's own header)", "In every skin, 69+"),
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
    "Dynamic Island). Plugins and Report a Problem stay on the first screen; on Android so do Background Activity and",
    "Push Notifications. “—” means the platform doesn't have the feature yet; “331+” is the first build that has it.",
    "Checked against iPhone build 336 and Android build 70.",
    "",
    "On Android the paths depend on the skin. The iOS skin has no AlkuGram row in Settings (only the logo in Chats opens",
    "it), but Settings itself has Background Activity, LARP, Bottom Bar and Restore Conversations. The Built-in skin",
    "keeps the AlkuGram row, and calls Appearance “Chat Settings”.",
    "",
    "The App Store build for iPhone leaves some features out, among them plugins, hidden messages, LARP and writing as",
    "other accounts.",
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


labels = {f.label("en") for cat in features.CATEGORIES for f in cat["items"]}
for table in (PAGE_OF, ANDROID, ANDROID_DESC, IOS, DESC):
    for label in table:
        if label not in labels:
            print("not in the catalog any more:", label)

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
        desc = DESC.get(label, desc)
        if label in ANDROID_DESC:
            desc += " *Android:* " + ANDROID_DESC[label]
        elif f.ios and f.android and f.android_desc:
            desc += " *Android:* " + f.description("android", "en")
        lines.append(f"| {cell(label)} | {cell(desc)} | {cell(IOS.get(label) or f.path('ios', 'en'))} | {cell(android_path(f, label))} |")
        count += 1
    for label, desc, ios, android in EXTRA.get(cat["key"], []):
        lines.append(f"| {cell(label)} | {cell(desc)} | {cell(ios)} | {cell(android)} |")
        count += 1
    lines.append("")
out.write_text("\n".join(lines))
print(out, count, "features")
