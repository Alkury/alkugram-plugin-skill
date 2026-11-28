# AlkuGram Plugin Skill

Write [AlkuGram](https://t.me/alkugram) plugins with an AI assistant.

- **`PLUGIN_API.md`**: the full plugin API for JavaScript (`.js`) and exteraGram-style Python (`.plugin`) plugins on
  iPhone and Android (one API, the same file runs on both). Give it to ChatGPT, Claude, Gemini or any other assistant together with your task.
- **`skills/alkugram-plugin/`**: a ready skill for Claude Code and other agents that support `SKILL.md`. Next to
  the API it holds `CLIENT_FEATURES.md` (everything the client already does natively, with the settings path on iOS
  and Android) and `PORTING.md` (moving exteraGram / Android plugins to AlkuGram), so the assistant needs no client
  source code.
- **`examples/`**: working plugins: *Keep Reply* keeps the reply bar after sending in groups; *NewYear Interface*
  (`atmospheric_snow_ios.plugin`) and *Interface Lab* show the `alkugram_ui` interface effects.

## What's new for plugins

| Client | Build | Added |
|---|---|---|
| iPhone | 281 | `alkugram_ui`: particles and emoji rain, screen filter, NewYear snow and decorations, client options while the plugin runs. A turned-off or deleted plugin's timers, callbacks, menu items, settings and looks are removed at once. |
| Android | current | `.plugin` (pocketpy) and `.js` (QuickJS, `async`/`await`) plugins with the same API as iPhone, safety check, keep-reply. `alkugram_ui` is being ported. |

## Using it with any AI chat

1. Upload `PLUGIN_API.md` and describe the plugin, for example: “a plugin that turns `.tr text` into an English
   translation”.
2. Save the answer as `name.js`, or as `name.plugin` for the Python format.
3. Install it in AlkuGram in one of two ways:
   - **AlkuGram Settings ▸ Plugins ▸ From File**;
   - send the file to Saved Messages, touch and hold it, then tap **Install Plugin**.

## Porting an exteraGram or Android plugin

Give the assistant the plugin together with `PLUGIN_API.md` and `PORTING.md` and ask it to “port this to AlkuGram”.
It tells you what carries over, what it rewrites and what can't work without a native feature, then writes a file
that runs on both iPhone and Android.

## Using it with Claude Code

```bash
mkdir -p ~/.claude/skills && cp -r skills/alkugram-plugin ~/.claude/skills/
```

After that, ask Claude Code to “write an AlkuGram plugin that…”.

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
