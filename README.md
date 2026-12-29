# AlkuGram plugin and skin skills

Write [AlkuGram](https://t.me/alkugram) plugins and skins with an AI assistant.

- **`PLUGIN_API.md`**: the full plugin API for JavaScript (`.js`) and exteraGram-style Python (`.plugin`) plugins on
  iPhone and Android (one API, the same file runs on both). Give it to ChatGPT, Claude, Gemini or any other assistant together with your task.
- **`skills/alkugram-plugin/`**: a ready skill for Claude Code and other agents that support `SKILL.md`. Next to
  the API it holds `CLIENT_FEATURES.md` (everything the client already does natively, with the settings path on iOS
  and Android) and `PORTING.md` (moving exteraGram / Android plugins to AlkuGram), so the assistant needs no client
  source code.
- **`skills/alkugram-skin/`**: a second skill, for skins (`.alkuskin`) of AlkuGram for Android: colors, bubbles, chat
  background, font and tab icons of the whole app (build 70 and later), and the layout of Settings and the chat list
  (build 69 and later). It has the package format, a guide to the Loom language, three example skins and a script that
  checks and packs a skin.
- **`examples/`**: working plugins: *Keep Reply* keeps the reply bar after sending in groups; *NewYear Interface*
  (`atmospheric_snow_ios.plugin`) and *Interface Lab* show the `alkugram_ui` interface effects; *Audius Music*
  (`audius_music.plugin`) connects a music service to the Telegram player and *Player Theme* (`player_theme.js`)
  restyles the player and adds a “like” button; *Loom demo* (`loom_demo.js`) is a settings page and a message card
  written in Loom (experimental, iPhone 294+ and Android 65+); *Delete My Messages* (`delete_my_messages.js`) deletes
  all your messages in a group via `sendRequest` (a composer command and a message action, FLOOD_WAIT handling).

## What's new for plugins

| Client | Build | Added |
|---|---|---|
| Android | 70 | No plugin API changes. Skins now change the look of the whole app and can be made in the app itself (see [Skins](#skins)). |
| Android | 69 | No plugin API changes since build 65. New in the client: skins for Settings and the chat list, a separate format with its own skill (see [Skins](#skins)). |
| iPhone | 311–336 | `onIncoming` also gets messages from muted chats (328+). Loom screens draw more views: sliders, segments, pickers, charts, long lists, web images. The App Store build has no plugins. |
| Android | 65 | Same plugin API as iPhone, now with the music player (`AlkuGram.player` / `alkugram_player`: services, search, queues, sending tracks, login, events, controls, player style and buttons; no bottom-bar service tabs yet), Loom screens (`AlkuGram.ui.openLoom` / `settingsLoom`, a subset of the renderer), `alkugram_ui` effects (particles, screen filter, flow, NewYear snow; JS `AlkuGram.ui.set…`; `set_options` ignored), background keep-alive (`AlkuGram.keepAlive` / `keep_alive`), `AlkuGram.log`, Python `hashlib`, dict headers in `requests`, `\/` and `\uXXXX` in JSON. Supergroups are `chat.type` `"channel"`, `onIncoming` gets muted chats, a cancelled send clears the composer, tapping a `.js` / `.plugin` file opens the install dialog. Client features: settings split into pages as on iPhone, plus the new Android features in `CLIENT_FEATURES.md`. |
| iPhone | 308 | `AlkuGram.sendRequest` takes the internal chat ids plugins get (`chat.id`, `message.chatId`) for `peer`, `channel`, `user_id` and the like, as well as Bot API ids. Earlier builds answered `PEER_NOT_FOUND` for groups and channels given an internal id. |
| iPhone | 294 | Experimental native screens written in Loom, Telegram's UI language: `AlkuGram.ui.openLoom` and `AlkuGram.settingsLoom` (JS only). On Android from build 65. |
| iPhone | 290 | Music player API, the same in JS (`AlkuGram.player`) and Python (`alkugram_player`): player style, buttons, events, playback control, music services (search, playing in the Telegram player as a queue, sending a track to a chat, OAuth login). Plugins can be shared as a file with an AlkuGram mark. |
| iPhone | 281 | `alkugram_ui`: particles and emoji rain, screen filter, NewYear snow and decorations, client options while the plugin runs. A turned-off or deleted plugin's timers, callbacks, menu items, settings and looks are removed at once. |
| Android | before 65 | `.plugin` (pocketpy) and `.js` (QuickJS, `async`/`await`) plugins with the same API as iPhone, safety check, keep-reply. |

## Install in one step

**Claude Code** (in a chat with Claude Code):

```
/plugin install alkugram-plugin --marketplace Alkury/alkugram-plugin-skill
```

Or from a terminal, for older Claude Code versions:

```bash
claude plugin marketplace add Alkury/alkugram-plugin-skill && claude plugin install alkugram-plugin@alkugram
```

Updates arrive with `/plugin update alkugram-plugin`.

**Claude Code, Codex and other agents that read `SKILL.md`, without the plugin system:**

```bash
curl -fsSL https://raw.githubusercontent.com/Alkury/alkugram-plugin-skill/main/install.sh | sh
```

**Claude (claude.ai, desktop and mobile apps):** download
[`alkugram-plugin.zip`](https://github.com/Alkury/alkugram-plugin-skill/raw/main/dist/alkugram-plugin.zip) or, for skins,
[`alkugram-skin.zip`](https://github.com/Alkury/alkugram-plugin-skill/raw/main/dist/alkugram-skin.zip), then
Settings ▸ Capabilities ▸ Skills ▸ Upload skill.

**ChatGPT:** open the *AlkuGram Plugins* GPT (link coming soon). How it is set up: `chatgpt/GPT_SETUP.md`.

**Any other AI chat:** upload `PLUGIN_API.md` and describe the plugin.

After installing, ask: “write an AlkuGram plugin that turns `.tr text` into an English translation”. Save the answer
as `name.js` or `name.plugin` and install it in AlkuGram in one of two ways:
- **AlkuGram Settings ▸ Plugins ▸ From File**;
- send the file to Saved Messages and tap it (or touch and hold it, then tap **Install Plugin**).

## Skins

Ask: “make a dark violet AlkuGram skin with gradient bubbles” or “make an AlkuGram skin with small chat rows and a green
accent”. The assistant writes the skin, checks it and packs a `.alkuskin` file. Send it to the phone, then Settings ▸ Appearance ▸ Skin ▸ Import (with the Built-in skin the screen is
called Chat Settings). Skins work on Android only and can't reach messages or the network. Colors, bubbles, the chat background, the font and
tab icons need build 70; the layout of Settings and of chat rows works from build 69. Without an assistant: *Create* on the
same screen opens an editor (build 70 and later).

By hand, with Python 3.8 or later:

```bash
python3 skills/alkugram-skin/scripts/alkuskin.py pack skills/alkugram-skin/examples/compact
```

## Porting an exteraGram or Android plugin

Give the assistant the plugin together with `PLUGIN_API.md` and `PORTING.md` and ask it to “port this to AlkuGram”.
It tells you what carries over, what it rewrites and what can't work without a native feature, then writes a file
that runs on both iPhone and Android.

## Safety

AlkuGram checks every plugin's code before installing it and warns about anything risky:
- deleting the account;
- sessions or the password;
- payments;
- sending data to bots or webhooks;
- `eval` or obfuscated code;
- Python modules such as `subprocess` and `socket`.

A plugin written to `PLUGIN_API.md`'s rules installs without a warning. The check is a heuristic, not a guarantee:
install only plugins you trust.

The @AlkuHelperbot bot sends these files with `/plugins`.

`CLIENT_FEATURES.md` is generated from the bot's feature catalog: `python3 tools/gen_client_features.py <bot dir>`.
