# AlkuGram client features (iOS and Android)

What the AlkuGram client already does natively, generated from the official feature catalog. Read it before
writing a plugin: if a feature below already does the job, point the user to it instead of reimplementing it, and
never write a plugin that fights one of these settings. Paths starting with “AlkuGram ▸” are in AlkuGram Settings
(tap the AlkuGram logo in the chat list header). On both platforms the settings are grouped into pages: Privacy,
Deleted and Edited, Chats, Media and Sound, TON, Gifts and Numbers, Appearance, Block All Members (iPhone 307+ also
Dynamic Island). Plugins and Report a Problem stay on the first screen; on Android so do Background Activity and
Push Notifications. “—” means the platform doesn't have the feature yet; “331+” is the first build that has it.
Checked against iPhone build 336 and Android build 70.

On Android the paths depend on the skin. The iOS skin has no AlkuGram row in Settings (only the logo in Chats opens
it), but Settings itself has Background Activity, LARP, Bottom Bar and Restore Conversations. The Built-in skin
keeps the AlkuGram row, and calls Appearance “Chat Settings”.

The App Store build for iPhone leaves some features out, among them plugins, hidden messages, LARP and writing as
other accounts.

A plugin cannot call these features: the plugin API (`PLUGIN_API.md`) is the only interface.

## 🕵️ Privacy (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Spy mode | Open chats and stories without marking them read: the story's author won't see your view. A message you send in the chat still marks it read — that is a Telegram limit. | AlkuGram ▸ Privacy ▸ Spy mode | AlkuGram ▸ Privacy ▸ Spy mode |
| Ask before stories | Before someone else's story opens, AlkuGram offers to turn on Spy mode so the author won't see your view. *Android:* Before someone else's story, AlkuGram offers to turn on invisible mode so the author does not see your view. | AlkuGram ▸ Privacy ▸ Ask before stories | AlkuGram ▸ Privacy ▸ Ask before stories |
| Refine registration dates | Anonymously sends the (ID rounded to 100,000 → registration month) pairs Telegram itself shows. Your ID, names and numbers are not sent. This makes the registration date estimate in profiles more accurate for everyone. | AlkuGram ▸ Privacy ▸ Refine registration dates | AlkuGram ▸ Privacy ▸ Refine registration dates |
| Invisible mode | You do not appear online, even after sending a message, and “typing…” is not shown: people see “last seen … ago”. | AlkuGram ▸ Privacy ▸ Invisible mode | AlkuGram ▸ Privacy ▸ Invisible mode |
| Offline when minimized | Minimize AlkuGram and you show as offline to everyone right away, even with always-on background activity. Typing and background activity keep working. On by default. | AlkuGram ▸ Privacy ▸ Offline When Minimized | AlkuGram ▸ Privacy ▸ Offline When Minimized |
| Always online | You stay online while the app is running, including in the background. This cannot be combined with invisible mode. | AlkuGram ▸ Privacy ▸ Always online | AlkuGram ▸ Privacy ▸ Always online |
| Show that I use AlkuGram | Other AlkuGram users see an “Alk” badge by your name and the style of your wallet card. | AlkuGram ▸ Privacy ▸ Show that I use AlkuGram | AlkuGram ▸ Privacy ▸ Show that I use AlkuGram |
| Saving in restricted chats | Download media, copy text, and take screenshots where that is blocked, including private chats. Forwarding from there sends your own copy with a link to the original. Secret chats stay protected. | AlkuGram ▸ Chats ▸ Save in restricted chats | AlkuGram ▸ Chats ▸ Save in restricted chats |
| Hidden messages | To everyone in the chat the message looks ordinary (“ok”, “👍”), while AlkuGram users see the real text. Private chats and groups. It stays on for the chat until you hold Send ▸ Turn Off Hidden Mode. On iPhone 336+ captions and repeated sends are hidden too, links get no preview, drafts stay on the device, and text that can't be hidden (long or rich text, edits) isn't sent. | Hold Send ▸ Hidden Message; on/off — AlkuGram ▸ Privacy ▸ Hidden messages | Hold Send ▸ Hidden Message; on/off — AlkuGram ▸ Privacy ▸ Hidden Messages |
| Hidden chats | Chats removed from the main list. They open with biometrics; from here you can open a chat or put it back. | AlkuGram ▸ Privacy ▸ Hidden chats | AlkuGram ▸ Privacy ▸ Hidden chats |
| Ask for biometrics again | How long a protected chat or folder stays open: every time, until you leave the app, or for minutes or hours. | AlkuGram ▸ Privacy ▸ Ask for Face ID again | AlkuGram ▸ Privacy ▸ Ask for fingerprint |

## 🗑 Deleted and edited (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| 🗑 mark on deleted messages | Messages the other person deleted stay with you, marked. In an album, each deleted photo gets its own mark. | AlkuGram ▸ Deleted and Edited ▸ 🗑 mark on deleted messages | AlkuGram ▸ Deleted and Edited ▸ 🗑 mark on deleted messages |
| Dim deleted messages | Deleted messages are drawn faded. | AlkuGram ▸ Deleted and Edited ▸ Dim deleted messages | AlkuGram ▸ Deleted and Edited ▸ Dim deleted messages |
| ✏️ mark on edited messages | Edited messages get a mark. | AlkuGram ▸ Deleted and Edited ▸ ✏️ mark on edited messages | AlkuGram ▸ Deleted and Edited ▸ ✏️ mark on edited messages |
| Edit history | Earlier versions of the text are shown under the message, struck through (up to 10). | AlkuGram ▸ Deleted and Edited ▸ Edit history | AlkuGram ▸ Deleted and Edited ▸ Edit history |
| Smart edit | The latest edit only: removed words are struck through in the text, new words are highlighted. | AlkuGram ▸ Deleted and Edited ▸ Edit history ▸ Smart edit | AlkuGram ▸ Deleted and Edited ▸ Edit history ▸ Smart edit |
| Edits and deletions from bots | The same for bot messages. Off — bots behave as in regular Telegram. | AlkuGram ▸ Deleted and Edited ▸ Edits and deletions from bots | AlkuGram ▸ Deleted and Edited ▸ Edits and deletions from bots |
| One-time media | View-once and disappearing photos and videos are kept for you. Clearing the cache does not remove them — only a manual delete here does. | Settings ▸ Data and Storage ▸ Storage Usage ▸ One-time photos and videos | AlkuGram ▸ Deleted and Edited ▸ One-time media |
| Deleted messages in storage | How much space kept deleted messages take, by kind (photos, videos, text…) and by chat, with deletion of the ones you pick. | Settings ▸ Data and Storage ▸ Deleted Messages, or AlkuGram ▸ Deleted and Edited ▸ Deleted Messages in Storage (331+) | — |

## 💬 Chats (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Unread count on avatars | In groups, under a member’s avatar: how many of their private messages to you you have not read yet. | AlkuGram ▸ Chats ▸ Unread count on avatars | AlkuGram ▸ Chats ▸ Unread count on avatars |
| Menu on bot buttons | Hold a button under a bot's message or a button in a rich message to see what it sends or opens, and copy it. | AlkuGram ▸ Chats ▸ Menu on bot buttons | AlkuGram ▸ Chats ▸ Menu on bot buttons |
| Turn off ads | No sponsored messages in channels, and no ads in video or search — even without Premium. | AlkuGram ▸ Chats ▸ Turn off ads | AlkuGram ▸ Chats ▸ Turn off ads |
| No ads in News | No sponsored posts in the News tab (For You and Added) — AlkuGram doesn't even ask for them. On by default. | AlkuGram ▸ Chats ▸ No Ads in News | AlkuGram ▸ Chats ▸ No Ads in News |
| Disable Bot Widgets | Widgets in bot messages do not run; a placeholder shows instead. Protects from the widget vulnerability. | AlkuGram ▸ Chats ▸ Disable Bot Widgets | AlkuGram ▸ Chats ▸ Disable Bot Widgets |
| Translator | What translates messages: Telegram's servers or Apple's translator right on the iPhone (iOS 18+), offline and without limits. With Apple, Translate always shows, and the translation sheet stays Telegram's. | AlkuGram ▸ Chats ▸ Translator | — |
| Equalizer | 10 bands and presets for music and video: bass, rock, vocal and more. The same equalizer is in the full-screen player. *Android:* 10 bands and presets for music and video: bass, rock, vocal and more. The same equalizer is in the player's ⋮ menu. | AlkuGram ▸ Media and Sound ▸ Equalizer | AlkuGram ▸ Media and Sound ▸ Equalizer and noise reduction |
| Noise reduction when recording | Removes street, wind, traffic and keyboard noise from your voice messages before sending. The recipient needs nothing installed. | AlkuGram ▸ Media and Sound ▸ Noise reduction when recording | AlkuGram ▸ Media and Sound ▸ Equalizer and noise reduction ▸ When recording |
| Noise reduction when listening | Cleans noise from incoming voice and video messages while you listen. The messages themselves are not changed. | AlkuGram ▸ Media and Sound ▸ Noise reduction when listening | AlkuGram ▸ Media and Sound ▸ Equalizer and noise reduction ▸ When listening |
| Long video messages | Record a video message as long as you like, up to 30 minutes; on send it's split into 59-second ones (or your camera settings' length) plus the rest. On by default. | AlkuGram ▸ Media and Sound ▸ Long Video Messages | AlkuGram ▸ Media and Sound ▸ Long Video Messages |
| Voice messages as text | Incoming voice messages are transcribed on the device right away and shown as text. You can still listen as usual. | AlkuGram ▸ Media and Sound ▸ Voice messages as text | AlkuGram ▸ Media and Sound ▸ Voice Messages as Text |
| Three reactions with a triple tap | Tap a message three times quickly to add three chosen reactions at once. Several reactions on one message require Premium. | Settings ▸ Stickers and Emoji ▸ Quick Reaction | AlkuGram ▸ Chats ▸ Triple tap |
| Inline bots when you type @ | How many recent inline bots to show when the input field contains only “@”. | AlkuGram ▸ Chats ▸ Inline bots when you type @ | AlkuGram ▸ Chats ▸ Inline bots when you type @ |
| Delete if unread | Your private message is deleted for both sides if it is not read within the time you set. | AlkuGram ▸ Chats ▸ Delete if unread | AlkuGram ▸ Chats ▸ Delete if unread |
| Long messages | Text longer than 4096 characters: ask, send it as a .txt file, or split it into messages. | AlkuGram ▸ Chats ▸ Long messages | AlkuGram ▸ Chats ▸ Long messages |
| Jump to unread | The up arrow above the down button jumps to the first unread message: everywhere, only in private chats, or only in groups. | AlkuGram ▸ Chats ▸ Jump to unread | AlkuGram ▸ Chats ▸ Jump to unread |
| Blockchain explorer | Where to open wallet addresses and transactions, including gram.org links from Fragment. | AlkuGram ▸ TON, Gifts and Numbers ▸ Blockchain explorer | AlkuGram ▸ TON, Gifts and Numbers ▸ Blockchain explorer |
| toncenter key | Gifts and Fragment numbers are checked up to 10 times faster. AlkuGram gets a free key from @tonapibot by itself: it takes your active one or creates a new one. Offered on first launch, later in settings. You can also paste your own key. | AlkuGram ▸ TON, Gifts and Numbers ▸ toncenter key | AlkuGram ▸ TON, Gifts and Numbers ▸ toncenter key |
| Download speed | Normal, fast (3 files at once), or maximum (5 files). If Telegram starts limiting you, the speed drops on its own. | AlkuGram ▸ Media and Sound ▸ Download speed | AlkuGram ▸ Media and Sound ▸ Download speed |
| Views today | In your channels, next to a post’s views: the increase since 00:00, for example “1,234 (+340)”. | AlkuGram ▸ Chats ▸ Views today | AlkuGram ▸ Chats ▸ Views today |

## 🎨 Appearance (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Transparent messages | A slider for message-bubble transparency, and a liquid-glass effect for them. | Settings ▸ Appearance ▸ Message Corners | — |
| Liquid glass | Glass, blur behind panels, a light outline, and transparency for the header, tabs, and input field. On slower phones you can turn glass off. | — | AlkuGram ▸ Appearance ▸ Liquid glass |
| iOS design | The look of AlkuGram for iPhone: colors, font, rounded blocks, glass panels. | — | AlkuGram ▸ Appearance ▸ iOS design |
| iOS profile header | The profile and settings header as on iPhone. Turn it off for Telegram's new glass header. Works together with iOS design. | — | AlkuGram ▸ Appearance ▸ iOS profile header |
| Font | The font for the whole app: like Telegram, like iOS, Google Fonts with Cyrillic, or your own .ttf/.otf file. | — | AlkuGram ▸ Appearance ▸ Font |
| Contacts and Calls tabs | Hide or bring back the buttons in the bottom bar (Calls — in the iOS design). | — | AlkuGram ▸ Appearance ▸ Contacts / Calls tab |
| Seconds in the time | Message time shown down to the second. | AlkuGram ▸ Appearance ▸ Seconds in the time | AlkuGram ▸ Appearance ▸ Seconds in the time |
| Message IDs | The message number next to the time, for example “#1234 · 21:08”. | AlkuGram ▸ Appearance ▸ Message IDs | AlkuGram ▸ Appearance ▸ Message IDs |
| Hide avatars in groups | No sender avatars next to messages. | AlkuGram ▸ Appearance ▸ Hide avatars in groups | AlkuGram ▸ Appearance ▸ Hide avatars in groups |
| Hide stories | Removes stories above the chat list. | AlkuGram ▸ Appearance ▸ Hide stories | AlkuGram ▸ Appearance ▸ Hide stories |
| Hide the “All Chats” folder | Only your own folders stay above the chat list. The “All Chats” menu (editing and reordering folders) moves to the leftmost folder — bring “All Chats” back from there. | AlkuGram ▸ Appearance ▸ Hide “All Chats” Folder | AlkuGram ▸ Appearance ▸ Hide “All Chats” Folder |
| Monochrome | A black-and-white theme like Telegram for Mac: icons in Settings turn grey too, and words added in an edit are underlined. | Settings ▸ Appearance ▸ Monochrome | Settings ▸ Appearance (Built-in skin: Chat Settings) ▸ the Monochrome theme card |
| ID in profiles | Hide the “ID · DC · registration date” row in profiles. | AlkuGram ▸ Appearance ▸ ID in Profiles | AlkuGram ▸ Appearance ▸ ID in Profiles |
| Stories on avatars in chats | A ring around the avatar of a sender who has stories; watched ones in grey. | AlkuGram ▸ Appearance ▸ Stories on Avatars in Chats | AlkuGram ▸ Appearance ▸ Stories on Avatars in Chats |
| Open stories from the avatar | Tapping an avatar with a ring opens the stories. If the sender’s name isn’t shown nearby (a photo alone, say), the profile opens. | AlkuGram ▸ Appearance ▸ Open Stories from the Avatar | AlkuGram ▸ Appearance ▸ Open Stories from the Avatar |
| Hide Wallet | Removes the Wallet item from Settings. | AlkuGram ▸ TON, Gifts and Numbers ▸ Hide Wallet | AlkuGram ▸ TON, Gifts and Numbers ▸ Hide Wallet |
| Hide expired subscriptions | Expired subscriptions are not shown in My Stars. | AlkuGram ▸ Appearance ▸ Hide expired subscriptions | AlkuGram ▸ Appearance ▸ Hide expired subscriptions |
| Wallet of the +888 owner | In a profile, under an anonymous number: the wallet that holds it. | AlkuGram ▸ TON, Gifts and Numbers ▸ Wallet of the +888 owner | AlkuGram ▸ TON, Gifts and Numbers ▸ Wallet of the +888 owner |
| Image under the island | A picture, black, neon, or a gradient around the Dynamic Island (or the notch). It shows up on screenshots, with an AlkuGram label. | AlkuGram ▸ Dynamic Island | — |
| Label under the island | The AlkuGram label is visible on the screen, not only in screenshots. | AlkuGram ▸ Dynamic Island ▸ Label under the island | — |
| English interface | Every AlkuGram feature is translated into English — it follows the app language. | Settings ▸ Language ▸ English | Settings ▸ Language ▸ English |
| Skins | Built-in, iOS, or an imported `.alkuskin` file. A skin changes the layout of Settings and of the chat list's rows and, from build 70, the look of the whole app: colors of the light and dark theme, message bubbles, chat background, corners, glass, font and tab icons. Create copies the chosen skin and opens an editor (70+); hold a card to edit, export or delete it. Skins aren't plugins: the `alkugram-skin` skill writes them. Choosing iOS is the same setting as “iOS design”. | — | Settings ▸ Appearance ▸ Skin (Built-in skin: Settings ▸ Chat Settings ▸ Skin), 69+ |
| Change the profile photo | Set or change your photo right on the appearance screen. | Settings ▸ Change Profile Photo | Settings ▸ Appearance (Built-in skin: Chat Settings) ▸ Change Profile Photo, 69+ |
| Frame Rate | Auto (the system chooses), Highest, or one of the screen's rates, such as 120 or 144 Hz. | — | AlkuGram ▸ Appearance ▸ Frame Rate, 70+ |

## 🔋 Background and notifications (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Background activity | AlkuGram stays awake in the background while files are sending, eternal activity is on, or “always online” is on. *Android:* AlkuGram stays awake in the background while files are sending, eternal activity is on, or “always online” is on. Android requires a notification in the shade for this. | Settings ▸ Background Activity | AlkuGram ▸ Background activity |
| Waiting for messages | How long to keep waiting for new messages after you leave the app: 15 minutes, 1 hour, 3 hours, or always. This is the main background battery use. | Settings ▸ Background Activity | AlkuGram ▸ Background activity ▸ Waiting for messages |
| Live Activity | File uploads, eternal activity, quick toggles (spy, invisible, online), connection, unread chats, and downloads — in the Dynamic Island and on the Lock Screen. Hold the island to open the action menu. | Settings ▸ Background Activity ▸ Show in the Island | — |
| New messages in the island | Messages drop out of the island, and a tap opens the chat. This replaces push notifications, but uses more battery. | Settings ▸ Background Activity ▸ New Messages | — |
| Notification in the shade | Upload and download progress, eternal activity, connection, and unread chats — in the shade and on the Lock Screen. The notification buttons toggle spy, invisible, and online without opening the app. | — | AlkuGram ▸ Background activity ▸ Show notification |
| Push notifications via the relay | Notifications through AlkuGram's push relay, or a relay of your own; the screen shows each account's registration and can switch to the background connection instead. | ✓ (not in the catalog) | AlkuGram ▸ Push Notifications |

## 📸 Camera and LARP (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Camera controls | Resolution and frame rate, separately for the back and front cameras. *Android:* Resolution and frame rate of the main and front cameras for story videos. | Settings ▸ Camera Control | AlkuGram ▸ Media and Sound ▸ Camera controls |
| Video message quality | Low (as in Telegram, 400×400), medium (512×512), or high (640×640) — better quality, but a shorter recording. *Android:* As in Telegram, medium (up to 27 s), or high (up to 14 s). | Settings ▸ Camera Control ▸ Recording Bitrate | AlkuGram ▸ Media and Sound ▸ Camera controls ▸ Video message quality |
| Video messages from the back camera | A video message starts recording on the back camera. | Settings ▸ Camera Control ▸ Video messages from the back camera | — |
| LARP | An official badge, an organization badge, and a phone number of your choice on your profile. Only you can see them — useful for screenshots and streams. | Settings ▸ LARP | AlkuGram ▸ Appearance ▸ LARP |

## 🧩 Plugins and more (setting)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Plugins | JavaScript plugins and .plugin files in the exteraGram (Python) format: they change text before sending, add items to the message menu, and call Telegram methods. | AlkuGram ▸ Plugins | AlkuGram ▸ Plugins |
| Plugin safety check | Before installing, AlkuGram reads the plugin's code and warns about risky things: deleting the account, sessions and the password, payments and gifts, sending data to other people's bots and webhooks, hidden code. An installed plugin's report is on its page. The check is not a guarantee: install plugins you trust. | AlkuGram ▸ Plugins ▸ a plugin ▸ Safety Check | AlkuGram ▸ Plugins ▸ hold a plugin ▸ Safety Check |
| Plugins written by AI | A plugin API reference for ChatGPT, Claude and other AI assistants: send it along with your task and the assistant writes a ready plugin. Get the files with /plugins in this bot. | Bot @AlkuHelperbot ▸ /plugins | Bot @AlkuHelperbot ▸ /plugins |
| Plugins for the music player | A plugin can restyle the player (down to a flowing background and a spinning cover), add its own buttons to it and connect a music service: search, listening right in the Telegram player as a gapless queue, and sending a track to a chat. A service can get its own tab on the bottom bar. Ready plugins — Yandex Music, Audius Music, Aurora Flow, Player Theme — are in the @AlkuPluginsBot catalog. | Full-screen player ▸ Services; tab — Settings ▸ Bottom bar; API: AlkuGram.player / alkugram_player | Full-screen player ▸ Services; API: AlkuGram.player / alkugram_player (no bottom-bar tab yet) |
| Plugin catalog | The @AlkuPluginsBot bot and the @alkugram_plugins channel: plugins by category, search, update notifications, and submitting your own plugins for review. Every plugin has a git-like version history: suggest a change to its author as your own branch, fork it, or download the whole repository. | The @AlkuPluginsBot bot | The @AlkuPluginsBot bot |
| Share a plugin | A plugin is sent as a file, not as code: its name and first line carry an AlkuGram mark. The recipient holds the file in the chat ▸ “Install Plugin”. | AlkuGram ▸ Plugins ▸ a plugin ▸ Share | — |
| Keep the reply after sending | A plugin can keep the reply bar above the composer, handy for answering one message several times in a row in groups. An example plugin is in the /plugins reference. | Plugin: chat.keepReply = true or params.keep_reply = True | Plugin: chat.keepReply = true or params.keep_reply = True |
| Blocking members: exceptions | Who to skip when blocking everyone: contacts, admins, bots. | AlkuGram ▸ Block All Members ▸ Do not block contacts / admins / bots | AlkuGram ▸ Block All Members ▸ Do not block contacts / admins / bots |
| Updates | When a new build comes out, a Download button appears in Settings. | AlkuGram ▸ Update available | AlkuGram ▸ Update available |
| Bottom bar | Up to three tabs or pinned chats between Chats and Settings. The search button on the right can be turned off. | Settings ▸ Bottom Bar | AlkuGram ▸ Appearance ▸ Bottom Bar |
| Restore conversations | iPhone 331+: a menu that reloads the chat list, downloads the full history from the server, finds groups and channels you left, and saves a copy on the device that survives logging out (not reinstalling). It lists every chat this device still has, also ones deleted from the chat list, to open read-only. *Android:* Only reloads the chat list, folders and recent messages from the server. | Settings ▸ Restore Conversations, or AlkuGram ▸ Deleted and Edited ▸ Restore Conversations | AlkuGram ▸ Deleted and Edited ▸ Restore conversations |
| Show hints again | Shows the hints again on screens that have hidden features. | AlkuGram ▸ Show Tips Again | AlkuGram ▸ Show hints again |
| Report a problem | A diagnostics file goes to @AlkuHelperbot: settings, signature, notifications. It has no messages or contacts. Crash reports go there too. | AlkuGram ▸ Report a Problem | AlkuGram ▸ Report a Problem |

## 💬 In chats (works without setup)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Eternal activity | “typing…”, “recording voice”, “choosing a sticker”, and other statuses stay until you stop them. “Always online” is there too. | Button in the chat header | Button in the chat header |
| Send several times | Send the message again a set number of times, with a gap in seconds or milliseconds. | Hold Send ▸ Send several times | Hold Send ▸ Send several times |
| Forward as a reply | A forward without the author is sent as a reply to the message you choose. | Forward ▸ Hide sender name, then swipe a message to reply | Forward ▸ Hide sender name, then reply to a message |
| Comments on posts with buttons | Telegram doesn’t open comments on a post with buttons, although they are in the discussion group. AlkuGram finds the post’s copy in the group and opens its comments. | Under a channel post ▸ Comments | — |
| Account order | Accounts can be reordered: the order changes both in Settings and in the account switcher. | Settings ▸ hold an account ▸ Move Up / Move Down | Settings ▸ hold an account ▸ Move Up / Move Down |
| Forward to Comments | Forward into the comments of any channel post: pick the channel, open the post's comments, and the message is ready to send. Telegram does not allow a forward with its author there, so it goes as a copy from you. | Forward ▸ channel ▸ To a Post's Comments | — |
| Write as other accounts | A paid monthly Stars subscription: in groups your other AlkuGram accounts appear in the “Send As” menu, and you can write as them without switching. iPhone 336+ refuses to send inline bot results this way. | Group ▸ the avatar left of the input field | Group ▸ the Send As avatar next to the input field |
| Music in inline bots | Tracks in inline bot results play right in the list, with a ▶︎/⏸ button. | Inline bot results | Inline bot results |
| One-Time Forward | A forwarded photo or video goes as view-once: the recipient opens it once. | Forward ▸ hold the forward bar above the input field ▸ Make One-Time | Forward ▸ tap the forward bar above the input field ▸ Make One-Time |
| Select from this author | Selects this member’s messages in the chat. *Android:* Selects this member’s messages in the chat (up to 100 — an Android limit). | In a group, hold a message ▸ Select from this author | In a group, hold a message ▸ Select from this author |
| Rules for one chat | Unlock with biometrics, hide from the chat list, do not mark as read, do not show “typing…” — separately for each chat. | Chat profile ▸ ⋯ ▸ AlkuGram | Chat profile ▸ ⋮ ▸ AlkuGram |
| Folder lock | The folder opens only with biometrics. | Hold the folder tab ▸ Protect folder with Face ID | Hold the folder tab ▸ lock with fingerprint |
| Block all members | Every member of a group or channel goes on your personal block list (this is not a ban inside the group). The reverse action is “Unblock all”. | Group or channel profile ▸ ⋯ ▸ Block all members | Group or channel profile ▸ ⋮ ▸ Block all members |
| Join requests in bulk | Approve or decline every join request at once, with progress and a way to cancel. | Group or channel ▸ Join Requests ▸ Approve all | Group or channel ▸ Join Requests ▸ Approve all |
| Transcription without Premium | Voice messages and video messages are transcribed without a subscription — on the device. | Transcribe button on a voice or video message | Transcribe button on a voice or video message |
| Saved Messages tags without Premium | Emoji tags on messages in Saved Messages work without a subscription. | Saved Messages ▸ hold a message ▸ tag | Saved Messages ▸ hold a message ▸ tag |
| Install a plugin from a chat | A plugin from a file someone sent is installed and turned on right away. | Hold a message with a .js / .plugin file ▸ Install plugin | Tap a .js / .plugin file in a chat, or hold the message ▸ Install plugin |
| Export a chat to HTML | The whole conversation as one HTML page with the chat's background, with or without photos. It runs in the background, the progress bar stays when you leave the screen, and the file arrives in Saved Messages. *Android:* The whole conversation as one HTML page with the chat's background, with or without photos. | Chat profile ▸ ⋯ ▸ AlkuGram ▸ Export Chat | Chat profile ▸ ⋮ ▸ Export chat |
| News without the archive | News can hide posts from archived channels, and any channel can leave the feed: hold its post ▸ Remove Channel from News. | News ▸ ⋯ ▸ Hide Archived Channels | AlkuGram ▸ Chats ▸ Hide Archived Channels in News |
| All scheduled | All scheduled messages of a group with topics on one screen, including those from deleted topics that would otherwise still be sent. Delete them one by one, or all from deleted topics at once. | — | Group with topics ▸ ⋮ ▸ All scheduled |
| Notifications clear themselves | When you open a chat, its notifications leave the screen, even in spy mode. | Open the chat | Open the chat |
| Replies to my story | A Replies tab in your story's viewers list collects the private replies to it; a row opens the reply in that chat. | ✓ (not in the catalog) | Your story ▸ viewers ▸ Replies |
| Membership notices | “Joined”, “added” and “removed” notices can be selected, copied and deleted like messages. | Hold the notice (331+) | — |

## ✉️ Messages (works without setup)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Edit history button | Shows what the message said before the edit, and switches between the smart view and every version. | The clock button next to an edited message | The clock button next to an edited message |
| Jump to the original | Opens the message you forwarded from, including in Saved Messages. | The button next to your forward | The button next to your forward |
| Exact view count | The full view count, “1,234,567” instead of “1.2M”. | Under a channel post | Under a channel post |
| .ton links | Open the Tonsite, copy the address; you can see whether a Telegram account is linked to it. | Hold a link to a .ton domain | Hold a link to a .ton domain |
| 0.5× zoom | A 0.5× wide-angle zoom and a scale you can drag with your finger. | Camera: pinch apart with two fingers | Camera: pinch apart with two fingers |

## 👤 Profiles (works without setup)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| User ID | Numeric ID, data center and registration month: exact when Telegram shows it, otherwise estimated from the ID. Tap to copy the ID. *Android:* Numeric ID, data center and registration month: exact when Telegram shows it, otherwise estimated from the ID. Tap to copy the ID. | Profile: the first line on the card | Profile: the first line on the card |
| Search by ID | Type a numeric ID in chat search to find a user without a username. tg://user?id= links open the profile too. | Chat list search | Chat list search |
| Wallet balance | The balance of the linked Gram wallet; a tap opens the wallet card. | Profile: “Balance” under the status | Profile: “Balance” under the status |
| Username card | Tap a purchased username to open its card: a color picked by the name, the purchase date, the price in TON and in dollars at that day's rate, a Fragment link. On iPhone 331+ swipe between the person's purchased usernames. | Profile ▸ a purchased username | Profile ▸ a purchased username |
| Alk badge | This person uses AlkuGram too. | Profile: after the status | Profile: after the status |
| Where a number and usernames come from | Owned, probably owned, rented or for sale — who holds a +888 number or a username on the blockchain. The mark also shows on the main username’s card in the Share sheet. | Profile: under the number and usernames | Profile: under the number and usernames |
| Gifts on rent | Gifts on a rental contract are marked in red. | Profile ▸ Gifts | Profile ▸ Gifts |
| Detailed rating | When pending points will count (for each purchase separately) and how many stars are left until the next levels. | Profile ▸ rating level | Profile ▸ rating level |
| Paid messages | Whether to ask for the price before every message you send to the group. | Group profile ▸ Paid message confirmation | Group profile ▸ Paid message confirmation |
| Expired and deleted stories | A person's stories that expired or were deleted, if this device saw them. Nothing is asked of the server. | Profile ▸ the ⏳ Expired tab (331+) | — |
| Color of a username | Preview the card color a purchased username gets. | Share sheet of a t.me/username link ▸ … ▸ Username color (331+) | — |
| Profile opens out of the chat header | The profile grows out of the chat's title and shrinks back into it, following the finger. | ✓ (Telegram's own animation) | Tap the chat's title; iOS skin only, 69+ |
| Gifts around the avatar | Pinned gifts orbit the avatar in profiles and in Settings. | ✓ (Telegram's own header) | In every skin, 69+ |

## 🎵 Music and storage (works without setup)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Player | Full-screen player: lyrics, queue, equalizer and sleep timer (after N minutes or at the end of the track). Plays WAV too. *Android:* Lyrics, equalizer and a sleep timer (in N minutes or at the end of the track). | Player ▸ tap the cover | Player ▸ ⋮ |
| Go to the track | A button on the right of the player opens the chat the track was sent in and scrolls to the message. | Player ▸ the button on the right | Player ▸ the button next to the title |
| Stories with sharing disabled | A public story whose author disabled sharing can be sent to a chat as a link, or as the photo/video with the link in the caption (the latter with “Save in protected chats”). | Story ▸ Share | Story ▸ Share |
| Title and artist | Set the track title and artist — that is how it is labeled in the chat and in the player. | When you send music | When you send music |
| Detailed storage | A separate line for each kind of data: voice and video messages, sticker frames, video previews, logs. The cache limit is actually enforced. | Settings ▸ Data and Storage ▸ Storage Usage | — |
| Share to AlkuGram | Send from other apps through Share; Telegram links open via alkugram://. | The Share menu in any app | — |
| Log in with a QR code | Log in by scanning a code from another device where you are already logged in; the screen shows the network and proxy status. | — | Login screen ▸ Log in with a QR code |

## ⭐️ Stars and wallet (works without setup)

| Feature | What it does | iOS | Android |
| --- | --- | --- | --- |
| Stars for crypto | Any number of stars via CryptoBot or xRocket. | — | Buy Stars ▸ Buy with crypto |
| Exact star amount | Enter an exact number; the slider goes up to your balance, not to 10,000. | Sending stars: tap the amount above the slider | Sending stars: tap the amount above the slider |
| Wallet | A card with a style you choose, History, Assets, and Collections tabs, every NFT and Telegram gift on the card, and .ton domain transfers. Every NFT shows as a card in Collections and in the transfer history, and can be sent from there. *Android:* Telegram's official Gram Wallet, with a card skin of your choice (Wallet ▸ ⋮ ▸ Appearance; other AlkuGram users' cards show their own skin), GRAM coins on the card and every NFT transfer in the history. After the update, import your wallet again with its 24 words. | Settings ▸ Wallet | Settings ▸ Wallet |
| GRAM coins | GRAM coins for your balance on the wallet card: they pour in when it opens, roll as you tilt the phone, and more drop in on a deposit. | Wallet ▸ Appearance ▸ GRAM coins on the card | AlkuGram ▸ TON, Gifts and Numbers ▸ GRAM coins on the card; also Wallet ▸ ⋮ ▸ Appearance |
| Marketplace prices | In a gift's sheet: the model and backdrop floors, listings and the average sale from the Portals and MRKT markets, and a button that opens the market on that model. *Android:* In a gift's sheet: the model and backdrop floors, listings, recent sales and an estimated sale price (with a range when it is uncertain, in TON and dollars), calibrated on Portals and MRKT sales. | AlkuGram ▸ TON, Gifts and Numbers ▸ Marketplace Prices | AlkuGram ▸ TON, Gifts and Numbers ▸ Marketplace Prices |
| Withdraw a gift | Before a gift is withdrawn: Fragment, to the wallet, or cancel. | Gift ▸ Withdraw | Gift ▸ Withdraw |
| Gift owner | When a gift shows only its owner's name, AlkuGram finds the profile (in the chat or profile the gift was opened from) and shows a link and the ID. *Android:* If a gift's owner is hidden, AlkuGram shows their ID and an Open button. Anonymous gifts on your profile get a Sender ▸ Find out row. | Gift ▸ “Owner” row | Gift ▸ “Owner” row |
