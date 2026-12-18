# AlkuGram Plugin Skill

Write [AlkuGram](https://t.me/alkugram) plugins with an AI assistant.

- **`PLUGIN_API.md`**: the full plugin API for JavaScript (`.js`) and exteraGram-style Python (`.plugin`) plugins on
  iPhone and Android (one API, the same file runs on both). Give it to ChatGPT, Claude, Gemini or any other assistant together with your task.
- **`skills/alkugram-plugin/`**: a ready skill for Claude Code and other agents that support `SKILL.md`. Next to
  the API it holds `CLIENT_FEATURES.md` (everything the client already does natively, with the settings path on iOS
  and Android) and `PORTING.md` (moving exteraGram / Android plugins to AlkuGram), so the assistant needs no client
  source code.
- **`examples/`**: working plugins: *Keep Reply* keeps the reply bar after sending in groups; *NewYear Interface*
  (`atmospheric_snow_ios.plugin`) and *Interface Lab* show the `alkugram_ui` interface effects; *Audius Music*
  (`audius_music.plugin`) connects a music service to the Telegram player and *Player Theme* (`player_theme.js`)
  restyles the player and adds a “like” button; *Loom demo* (`loom_demo.js`) is a settings page and a message card
  written in Loom (experimental, iPhone test builds 294+ and Android 65+); *Delete My Messages* (`delete_my_messages.js`) deletes
  all your messages in a group via `sendRequest` (a composer command and a message action, FLOOD_WAIT handling).

## What's new for plugins

| Client | Build | Added |
|---|---|---|
| Android | 65 | Same plugin API as iPhone, now with the music player (`AlkuGram.player` / `alkugram_player`: services, search, queues, sending tracks, login, events, controls, player style and buttons; no bottom-bar service tabs yet), Loom screens (`AlkuGram.ui.openLoom` / `settingsLoom`, a subset of the renderer), `alkugram_ui` effects (particles, screen filter, flow, NewYear snow; JS `AlkuGram.ui.set…`; `set_options` ignored), background keep-alive (`AlkuGram.keepAlive` / `keep_alive`), `AlkuGram.log`, Python `hashlib`, dict headers in `requests`, `\/` and `\uXXXX` in JSON. Supergroups are `chat.type` `"channel"`, `onIncoming` gets muted chats, a cancelled send clears the composer, tapping a `.js` / `.plugin` file opens the install dialog. Client features: settings split into pages as on iPhone, plus the new Android features in `CLIENT_FEATURES.md`. |
| iPhone | 308 | `AlkuGram.sendRequest` takes the internal chat ids plugins get (`chat.id`, `message.chatId`) for `peer`, `channel`, `user_id` and the like, as well as Bot API ids. Earlier builds answered `PEER_NOT_FOUND` for groups and channels given an internal id. |
| iPhone (test builds) | 294 | Experimental native screens written in Loom, Telegram's UI language: `AlkuGram.ui.openLoom` and `AlkuGram.settingsLoom` (JS only). Not in TestFlight or the App Store yet; on Android from build 65. |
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
[`alkugram-plugin.zip`](https://github.com/Alkury/alkugram-plugin-skill/raw/main/dist/alkugram-plugin.zip), then
Settings ▸ Capabilities ▸ Skills ▸ Upload skill.

**ChatGPT:** open the *AlkuGram Plugins* GPT (link coming soon). How it is set up: `chatgpt/GPT_SETUP.md`.

**Any other AI chat:** upload `PLUGIN_API.md` and describe the plugin.

After installing, ask: “write an AlkuGram plugin that turns `.tr text` into an English translation”. Save the answer
as `name.js` or `name.plugin` and install it in AlkuGram in one of two ways:
- **AlkuGram Settings ▸ Plugins ▸ From File**;
- send the file to Saved Messages and tap it (or touch and hold it, then tap **Install Plugin**).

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
