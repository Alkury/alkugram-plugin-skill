# AlkuGram Plugin API (iOS and Android)

This is the reference for writing AlkuGram plugins, for people and for AI agents (ChatGPT, Claude and others): give
this file to the assistant together with your task. It describes everything a plugin can use, so no client source
code is needed. iPhone and Android run the same API, so one plugin file works on both. Checked against iPhone build
336 and Android build 70. A note such as “iPhone 328+” names the first build that has something; no note means every
13.5 iPhone build and Android 65+. **The App Store build for iPhone has no plugins at all** (nor Loom, music services
or keep-alive).

AlkuGram runs two kinds of plugin:

| Kind | File | Runs in | Best for |
| --- | --- | --- | --- |
| **JavaScript** | `name.js` with a `// @name …` header | JavaScriptCore (iPhone) or QuickJS (Android), one isolated context per plugin; `async`/`await` and Promises work | new plugins, simplest API |
| **Python (exteraGram format)** | `name.plugin` with `__id__`, `__name__`, `class …(BasePlugin)` | AlkuGram's embedded Python (pocketpy, a Python 3 subset), one shared interpreter | porting exteraGram plugins |

**Installing:** AlkuGram Settings ▸ Plugins ▸ “From File” (Android: “From a File”) or “From Clipboard”. AlkuGram
Settings open from the AlkuGram logo at the top of Chats; Android with the Built-in skin also has an AlkuGram row in
Settings. You can also touch and hold a message with a `.js` or `.plugin` file (under 1 MB) and pick “Install Plugin”;
on Android tapping the file works too. In the plugin list each plugin can be switched off, opened for its settings
(iPhone: tap it; Android: touch and hold it) or deleted. **Share** (iPhone) sends the plugin as a file (to a chat or
another app) named `<name>_alkugram.plugin` / `.js`, with a `Shared via AlkuGram` comment added on top; the comment
doesn't change how it installs. Both have “Copy Code”; Android has no Share.

**Safety check:** before every install, AlkuGram reads the code and shows a report (section 4). Plugins that do none
of the danger or caution things install without a prompt.

Related files:
- `CLIENT_FEATURES.md`: what the client already does natively.
- `PORTING.md`: moving exteraGram and Android plugins to AlkuGram.

---

## 1. JavaScript plugins

### Header (required)

```js
// @name Reply Keeper
// @id reply-keeper
// @version 1.0
// @description Keeps the reply bar after sending in groups
// @author your_name
```

The first 40 lines are read. Only `@name` is required; without it the file isn't a plugin. `@id` sets the file name, so
a new version with the same `@id` replaces the old one; without it the id comes from `@name`. The whole rest of the line
is the value, so don't put a comment after it. `@min_version` (the AlkuGram version, such as `13.5`) is for the plugin
catalog; the client itself ignores it.

### Chat and message ids

- **Internal ids.** `chat.id`, `message.chatId` and `fromId` are AlkuGram's internal peer id (a 64-bit number),
  **not** the Bot API `-100…` id. Treat it as opaque.
- **Passing them back.** Give these ids unchanged to `sendMessage`, `react`, `setKeepReply` and `setInputText`.
- **The player is different.** `track.chat_id` and the `peer` of `AlkuGram.player.sendTrack` are Bot API-style dialog
  ids (`-100…` for channels and supergroups). On iPhone don't mix them with `chat.id`; `sendRequest` takes either.
- **`sendRequest`.** It takes `peer` (and `channel`, `user_id`…) as that same number and builds the input peer itself.
  `"self"` (or `"me"`), `"@username"` and a full `inputPeer…` object work too. A Bot API dialog id (`-100…` for channels
  and supergroups, `-chatId` for basic groups) works too. iPhone builds before 308 read only the Bot API form, so `peer:
  chat.id` failed there for groups and channels with `PEER_NOT_FOUND`; `examples/delete_my_messages.js` (`resolveChat`)
  converts the id for them. Android (65+) also finds the chat when it gets such an iPhone-converted id, so that
  conversion is harmless there.
- **Chat type.** Use `chat.type` (`private` / `group` / `channel` / `secret`, rarely `other`) or `message.isPrivate` to
  tell chats apart. Supergroups are `"channel"` on both platforms (their messages need `channels.*` methods); `"group"`
  is a basic group. Android builds before 65 reported supergroups as `"group"`.

### Hooks

```js
// Before a text message is sent. Return a string (replace), false (cancel), anything else (keep),
// or a Promise of one of these (awaited up to `timeout` ms, 1000–60000, default 15000; on failure or timeout the
// text goes back into the composer and nothing is sent).
AlkuGram.onOutgoing(function (text, chat) {
  // chat = { id, title, type: "private" | "group" | "channel" | "secret", replyToId? }
  // chat.keepReply = true;   // keep the reply bar above the composer after this message is sent
  return text;
}, { timeout: 15000 });

// Each incoming message, also while the chat is closed and in muted chats (iPhone 328+; earlier iPhone builds
// skipped muted chats). iPhone: the active account only; Android: every signed-in account.
AlkuGram.onIncoming(function (message) {
  // message = { id, chatId, text, outgoing, date, chatTitle, isPrivate, fromId?, fromName? }
});

// An item in the message context menu (touch and hold a message). Same message object.
AlkuGram.addMessageAction("Translate", function (message) { /* … */ });
```

`onOutgoing` sees the text typed in the composer; on iPhone also the caption of a photo or file. It does not see
stickers, voice messages or forwards. When several plugins register it, they run one after another (JS plugins sorted by
id, then Python ones), and each one gets the text the previous one returned. If a handler changes the text, its
formatting (bold, links, custom emoji) is lost; unchanged text keeps it. On Android a handler that doesn't return within
1.5 s is skipped and the message goes out unchanged, so return a Promise for anything slow. When a handler cancels
(returns `false`), nothing is sent and the composer is cleared, so a command such as `.tr` doesn't stay in the field.

A message action appears in the message's touch-and-hold menu under exactly the title you give it, with a bot icon and
no plugin name, so make the title say what it does. Android doesn't show them on scheduled messages.

### Actions

| Call | What it does |
| --- | --- |
| `AlkuGram.sendMessage(chatId, text, replyToId?)` | sends a text message |
| `AlkuGram.react(chatId, messageId, emoji)` | sets a reaction (a standard emoji); `""` removes it |
| `AlkuGram.setKeepReply(chatId, true/false)` | while on, the reply bar in that chat stays after every send |
| `AlkuGram.getInputText()` → Promise<string> | the text in the open chat's composer; `""` when no chat is open |
| `AlkuGram.setInputText(text, chatId?)` | replaces the open chat's composer text; with `chatId`, only if that chat is the open one |
| `AlkuGram.sendRequest(request, cb(result, error))` | any Telegram API method as your account, see below |
| `AlkuGram.toast(text)` | a toast at the bottom of the screen |
| `AlkuGram.notify(title, text)` | a local notification |
| `AlkuGram.copy(text)` | copies to the clipboard |
| `AlkuGram.storage.get(key)` / `.set(key, value)` | per-plugin storage of JSON values; it lasts until the plugin is deleted. A missing key reads as `null` or `undefined` (test with `== null`); setting `null` removes it |
| `AlkuGram.getSetting(key, default)` / `AlkuGram.setSetting(key, value)` | values from the settings page (same storage) |
| `console.log(...)` | the app log. `AlkuGram.log` and `console.error` / `warn` / `info` exist only on Android: on iPhone calling them throws |
| `AlkuGram.keepAlive(enabled, {always, limitMinutes})` | keeps AlkuGram running after it is minimized, see below |
| `fetch(url, {method, headers, body, timeout})` | HTTP(S). A `body` object is sent as JSON. `timeout` is in ms (1000–60000, default 20000); a response over 8 MB fails. The response has `status`, `ok`, `url`, `headers.get()` / `.has()` / `.forEach()`, `text()` and `json()` |
| `setTimeout`, `clearTimeout`, `sleep(ms)` | timers; `sleep` returns a Promise. There is no `setInterval` |

`sendRequest` takes TL objects as JSON. Set `_` to the method name and name the fields as in the TL schema
(core.telegram.org/methods). Constructors inside the request also use `_`:

```js
AlkuGram.sendRequest({ _: "messages.sendMessage", peer: chat.id, message: "hi", random_id: Date.now() },
  function (result, error) { if (error) AlkuGram.toast(error.text || String(error)); });
// or: AlkuGram.sendRequest("messages.getHistory", { peer: chat.id, limit: 10 }, cb)
// entities: { _: "messages.sendMessage", …, entities: [{ _: "messageEntityBold", offset: 0, length: 2 }] }
```

Results come back as JSON objects in the same shape, with `result._` set to the constructor name. Errors look like
`{ code, text }`, for example `FLOOD_WAIT_5`. The client's own errors are `PEER_NOT_FOUND`, `USERNAME_NOT_FOUND`,
`NO_ACCOUNT` and `BAD_REQUEST`. Integers too big for a JS number (over 53 bits, such as `access_hash`) come back as
strings; pass them back as they are.

**Keeping the app alive in the background:** `AlkuGram.keepAlive(true, { always: false, limitMinutes: 0 })` (Python:
`alkugram_ui.keep_alive(enabled=True, always=False, limit_minutes=0)`). With `always: false` AlkuGram stays up after it
is minimized only while something needs it (files uploading, endless activity, “always online”); with `always: true`,
for as long as it is in the background, so the plugin's hooks and timers keep running. `limitMinutes` stops it after
that many minutes in the background (0: no limit). `AlkuGram.keepAlive(false)` withdraws the request; when several
plugins ask at once the most generous request wins, and turning the plugin off or deleting it withdraws its request. It
costs battery, so ask only when the plugin's point needs it. iPhone plays silence; Android runs the AlkuGram background
service with its notification. On both it works only while the user has Background Activity on.

### Settings page and UI

```js
AlkuGram.settings([            // or a function returning rows, re-run each time the page opens
  { type: "header", text: "General" },
  { type: "switch", key: "enabled", text: "Enabled", default: true },
  { type: "input", key: "prefix", text: "Prefix", default: "." },
  { type: "selector", key: "mode", text: "Mode", items: ["A", "B"], default: 0 },   // value = index
  { type: "text", text: "Open menu", onClick: function () { AlkuGram.ui.openMenu("Menu", rows); } },
  { type: "divider", text: "A footnote under the section" }
]);
// Any row also takes `subtext`; switch, input and selector rows take `onChange: function (value) {…}`.
AlkuGram.ui.openSettings();                                   // opens this plugin's settings page
AlkuGram.ui.openMenu("Title", rowsOrFunction);                // a sub-page with the same row types
await AlkuGram.ui.alert("Title", "Text");
const ok = await AlkuGram.ui.confirm("Title", "Text");       // true / false
const value = await AlkuGram.ui.prompt("Title", "Hint", "initial");  // string or null
```

### Native screens: Loom (experimental: iPhone 294+, Android 65+)

> **Availability:** every iPhone build that has plugins, from build 294 (so not the App Store build), and Android from
> build 65. Check before relying on it: `if (AlkuGram.ui.openLoom) { … }`. Python plugins can't use it yet. A document
> that keeps to the shared list below runs on both platforms.

A plugin can show a whole screen of its own, written in **Loom**, Telegram's declarative UI language, and drawn natively
by the client. The Loom source is a string inside the plugin. The screen has its own state and bindings and can animate,
but it **can only change its own state and send events to the plugin** with `emit(name, …)`. It has no access to
Telegram, and no network except showing images from `https` URLs. Everything else (sending, storage, the player) the
plugin does in JS when an event arrives.

```js
// A screen pushed on top of the current one. Returns a handle.
const screen = AlkuGram.ui.openLoom(SOURCE, {
  title: "My screen",
  state: { text: "Hi", count: 0 },          // initial values of the document's `state` slots (object or function)
  onEvent: function (name, args, screen) { // emit("name", a, b) in the document → ("name", [a, b], handle)
    if (name === "done") { screen.close(); }
  },
  onClose: function () {}                   // the user left the screen
});
screen.set("count", 5);                     // change a state slot of the open screen
screen.close();

// The plugin's settings page as a Loom screen (replaces AlkuGram.settings rows).
AlkuGram.settingsLoom(SOURCE, {
  state: function () { return { enabled: AlkuGram.getSetting("enabled", true) }; },  // re-read on every open
  onEvent: function (name, args) {}
});
```

- **Saving settings:** `emit("setting", key, value)` in a document saves the plugin setting by itself, just like
  `AlkuGram.storage.set(key, value)`.
- **`setInputText`:** a screen opened from a message's menu still counts as being in that chat, so
  `AlkuGram.setInputText` fills the chat's message field. Close the screen afterwards.
- **Lifetime:** screens close when the plugin is switched off, reloaded or deleted.
- **Errors:** a syntax error throws `Error("Loom: …")` from `openLoom` / `settingsLoom`. Catch it and show it with
  a toast. The source may be up to 512 KB.

A Loom document: `state` lines first, then one view tree. A `.onChange` block receives the new value as `newValue`.

```
state enabled = true
state count = 0
state name = ""

ScrollView {
    VStack(spacing: 16, alignment: .leading) {
        VStack(spacing: 0) {
            HStack(spacing: 12) {
                Image("bell").foreground(.accent)
                Text("Enabled")
                Spacer()
                Toggle(isOn: $enabled).onChange { emit("setting", "enabled", newValue) }
            }.padding(14)
            Divider()
            HStack(spacing: 12) {
                Text("Taps: \(count)")
                Spacer()
                Button("+1") { withAnimation(0.25) { count += 1 } }
            }.padding(14)
            Divider()
            TextField("Your name", text: $name).padding(14)
        }.background(.card).cornerRadius(12)
        Progress(value: count, maxValue: 10).frame(height: 6)
        Button("Save") { emit("setting", "name", trim(name)); emit("saved") }
            .frame(maxWidth: .infinity).padding(14).background(.accent).foreground(.accentText).cornerRadius(12)
    }.padding(16)
}
```

What both platforms draw (iPhone 13.5, Android 65+):
- **Views:** `Text`, `VStack` / `HStack` / `ZStack`, `Spacer`, `Divider`, `Rect`, `Circle`, `ScrollView`, and `List` for
  long lists: `ScrollView { List { for item in items key item.id { Text(item.title) } } }`.
- **Controls:** `Button`, `Toggle`, `TextField`, `SearchField`, `CodeField`, `Progress`, `Spinner`, and the ones below.
- **Images:** `Image("sf.symbol.name")` or `Image("https://…")` (`https` only, up to 8 MB on iPhone; give it a
  `.frame`). Android maps SF Symbol names to Telegram's icons or plain glyphs, so pick common ones (`bell`, `heart`,
  `star`, `gear`…).
- **Charts:** `Chart` and `PieChart`.
- **Particles:** `.particles(birthRate:lifetime:velocity:…, image: "snowflake", color: "#9fd3ff")`. For an effect on
  top of the screen, put it in a `ZStack` on a `Rect().hitThrough()`.
- **Shaders:** `MetalView("aurora")`, `MetalView("gradient")`; a plugin can't bring its own shader code.
- **Modifiers:** padding, frame, background, foreground / color, font (`.headline`, `.subheadline`, `.footnote`,
  `.caption`…), cornerRadius, border, opacity, offset, rotation, scale, hidden, disabled, `withAnimation`.
- **Language:** `if`, `for … key`, `func`, `component`, and `await ui.confirm("Title", "Text")` in a button's action.
  `ui` needs `import ui` as the document's first line; without it iPhone refuses to compile the document.

```
import ui
state tab = 0
state volume = 3
state hex = "#2481cc"
state time = ["hours": 10, "minutes": 30]
state parts = [["id": "a", "count": 60, "color": "#2481cc"], ["id": "b", "count": 40, "color": "#ff8a3d"]]

VStack(spacing: 12) {
    Segments(titles: ["All", "Unread"], selected: tab).onChange { tab = newValue }
    Slider(value: $volume, minValue: 0, maxValue: 10)
    StepSlider(value: tab, steps: ["S", "M"]).onChange { tab = newValue }
    TimePicker(time: time).onChange { time = newValue }
    ColorPicker(color: hex).onChange { hex = newValue }
    PieChart(parts)
    Chart(type: .line, series: [["id": "a", "name": "A", "values": [3, 5, 2, 8], "color": "#2481cc"]], x: [1, 2, 3, 4])
        .frame(height: 180)
    Button("Reset") { if await ui.confirm("Reset?") { volume = 0 } }
}
```

**Android only:** `Picker`, `DatePicker`, `Form`, `Section` and `AsyncImage`. On iPhone they are a compile error
(`unknown view …`); use `Segments`, `TimePicker`, a `VStack` on `.card` and `Image("https://…")` instead. Physics, 3D
and audio aren't drawn on either platform.

- **Colors:** they follow the user's Telegram theme. Use `.background`, `.groupedBackground`, `.card`, `.text`,
  `.secondary`, `.accent`, `.accentText` (text on `.accent`), `.separator`, `.red`, `.green`, and Loom's named
  colors such as `.teal` and `.orange`.
- **Button text:** a title button (`Button("Title") { … }`) is filled by default, with `.accentText` (white) text on
  `.accent`. If you give it another background, such as `.background(.card)`, also set `.color(.accent)`, or the
  title is white on white.

### Not available in JavaScript

- **No local or browser APIs:** no file system, no DOM, no `require`/`import`.
- **Network:** `fetch` is the only network API. There is no `XMLHttpRequest` and no WebSocket.
- **Client data:** no access to other accounts, keys or the client's own settings.
- **Client screens:** a plugin can't change the client's own screens. (On Android the app's colors and
  the look of Settings and the chat list can be changed by a skin, a separate `.alkuskin` file; the `alkugram-skin` skill
  writes those.) Its own screens can be
  written in Loom (above: iPhone 294+, Android 65+). It can also turn on the native interface effects (`AlkuGram.ui`
  effects, see `alkugram_ui` in section 2).

---

## 2. Python plugins (exteraGram format)

```python
__id__ = "reply_keeper"
__name__ = "Reply Keeper"
__description__ = "Keeps the reply bar after sending in groups"
__author__ = "your_name"
__version__ = "1.0"
__min_version__ = "11.12.0"

from base_plugin import BasePlugin, HookResult, HookStrategy, MenuItemData, MenuItemType
from ui.settings import Header, Switch, Input, Selector, Text, Divider
from client_utils import send_request, send_text, set_keep_reply
from ui.bulletin import BulletinHelper

class ReplyKeeper(BasePlugin):
    def on_plugin_load(self):
        self.add_on_send_message_hook()

    def create_settings(self):
        return [Header(text="General"), Switch(key="enabled", text="Enabled", default=True)]

    def on_send_message_hook(self, account, params):
        if self.get_setting("enabled", True) and params.replyToMsg is not None:
            params.keep_reply = True       # AlkuGram: keep the reply bar after this send
            return HookResult(strategy=HookStrategy.MODIFY, params=params)
        return HookResult()
```

### What works

**`base_plugin`**
- **`BasePlugin` methods:**
  - lifecycle: `on_plugin_load`, `on_plugin_unload`, `create_settings`;
  - settings: `get_setting(key, default)`, `set_setting(key, value)`, `export_settings()`, `import_settings(dict)`;
  - logging: `log(text)` and `self.logger.info/warning/error`;
  - hooks and menus: `add_on_send_message_hook(priority=0)`, `add_menu_item(MenuItemData)` (returns an id) and
    `remove_menu_item(id)`.
- **`on_send_message_hook(account, params)`:**
  - **Fields:** `params.message` (text); `params.peer` (dialog id, Bot API style: `-100…` for channels);
    `params.replyToMsg` (`MessageObject` or `None`); `params.keep_reply`; `params.entities`.
  - **Styled text:** `params.entities` is a `JList` of `TLRPC.TL_messageEntity…` objects (`offset` and `length` in
    UTF-16 units). Change it, return `MODIFY`, and the message goes out with that formatting.
  - **Return:** `HookResult(strategy=…, params=params)`. `CANCEL` stops the send. `MODIFY` sends
    `params.message`. `MODIFY_FINAL` does the same and also skips lower-priority hooks. `HookResult()` or `DEFAULT`
    changes nothing.
  - **Timeout:** the hooks get 2 seconds in total.
- **`MenuItemData(menu_type=MenuItemType.MESSAGE_CONTEXT_MENU, text=…, on_click=fn, subtext=…, priority=…)`:**
  - **`fn`** receives `{"message": MessageObject, "dialog_id": …, "account": …}`.
  - Only `text` shows in the menu; `subtext`, `icon` and `condition` are accepted and ignored.
  - **`MessageObject` fields:** `messageText`; `messageOwner.id`, `.message`, `.date`, `.out`, `.from_id`, `.peer_id`
    (`user_id` / `chat_id` / `channel_id`).
  - **`MessageObject` methods:** `getId()`, `getDialogId()`, `getSenderId()`, `isOut()`.

**`ui.settings`**
- **Rows:**
  - `Header(text)`;
  - `Divider(text)`;
  - `Text(text, subtext, accent, red, on_click)`;
  - `Switch(key, text, default, subtext, on_change)`;
  - `Input(key, text, default, subtext, on_change)`;
  - `EditText(key, hint, default, on_change)`;
  - `Selector(key, text, items, default, on_change)` (the value is an index).
- **Use keyword arguments:** the positional order differs from this list (`Selector` takes `default` before `items`).
- **Ignored:** `accent` and `red` on `Text`, icons, `on_long_click` and `create_sub_fragment`, and `multiline`,
  `max_length` and `mask` on `EditText`.
- **Callbacks:** `on_change` receives the new value. `on_click` receives one argument (`None`).

**`ui.bulletin.BulletinHelper`**
- **Methods:** `show_info`, `show_error`, `show_success`, `show_simple`, `show_two_line`, `show_with_button`,
  `show_undo`, `show_copied_to_clipboard`, `show_link_copied`.
- **Behaviour:** all of them show a toast. `show_undo` runs `on_action` after 3 s.

**`client_utils`**
- **Requests:** `send_request(request, callback)` returns a token; `cancel_request(token)` cancels it. `request` is a
  `TLRPC.TL_…` object or a dict `{"_": "messages.getHistory", …}`. The callback is `callback(response, error)`.
- **`send_text(peer, text, replyToMsg=None, parse_mode=None)`:** plain text by default. With `parse_mode="html"` it
  supports `b strong i em u ins s strike del
  code pre tg-spoiler blockquote a` and `br`. `<a href="tg://user?id=…">` mentions a user.
- **Other message calls:** `send_message({"peer":…, "message":…, "replyToMsg":…}, parse_mode=None)`,
  `edit_message(message_obj, text, parse_mode=None)`, `set_keep_reply(peer, True/False)`.
- **`run_on_queue(fn, queue=None, delay_ms=0)`:** queue names are accepted, but everything runs on the plugin
  queue.
- **Android-style accessors:**
  - `get_last_fragment()`: `getDialogId()`;
  - `get_account_instance()`;
  - `get_messages_controller()`: `getUser`, `getChat`, `getUserOrChat`, `getInputPeer`, `getInputUser`,
    `getInputChannel`;
  - `get_user_config()`: `getCurrentUser`, `getClientUserId`;
  - `get_connections_manager()`: `sendRequest`, `cancelRequest`.

**`org.telegram.tgnet.TLRPC`**
- **Objects:** any `TLRPC.TL_<method or constructor>()` from the current layer. Fields are named as in Android's Java
  classes (snake_case).
- **Values:** unset fields read as `None`. Vectors are `JList` (`size()`, `get(i)`, `add()`, iteration).
- **Replies:** responses come back as the same objects, and errors as `TL_error` (`code`, `text`).

**Other modules**
- **`requests`:** `get`, `post`, `request`; the response has `status_code`, `ok`, `url`, `text`, `json()`, `headers`
  and `raise_for_status()`. Calls are synchronous, with `timeout=15` (seconds) by default; a failure raises
  `requests.RequestException`. Percent-encode the values of a form `data=` dict yourself. `headers=` takes any dict
  (Android builds before 65 failed on it).
- **`hashlib`:** `md5`, `sha1`, `sha256`, `sha512` and `new(name)`, computed natively; `update()` takes `str` (UTF-8)
  or bytes, then `hexdigest()`, `digest()` or `copy()` (Android from build 65).
- **`threading`:** `Thread`, `Timer`, `Lock`. Tasks are queued on the plugin thread, not run in parallel.
  `Timer.cancel()`, `Thread.join()` and `Lock` do nothing: to stop a timer, check a flag of your own when it fires.
- **`android_utils`:** `log`, `run_on_ui_thread`, `copy_to_clipboard`.
- **`markdown_utils.parse_markdown`:** returns the text, with no entities.
- **Standard modules:** `html.escape/unescape`, `re`, `json`, `time`, `random`, `math`. `json.loads` reads `\/` and
  `\uXXXX` escapes, surrogate pairs included (Android from build 65).
- **Java stand-ins:** `java.lang` / `java.util` (`Integer`, `Long`, `String`, `ArrayList`, `HashMap`,
  `System.currentTimeMillis()`), plus `jint`, `jlong`, `jstr`.

### What does not work (iPhone and Android alike)

- **The Java bridge:**
  - real Android classes (`android.*`, `androidx.*`, `org.telegram.ui.*`, and `org.telegram.messenger.*` beyond the
    shims above);
  - `jclass(...)`, `dynamic_proxy(...)`;
  - `hook_utils` (`find_class`, method hooks);
  - `com.exteragram.*`.

  Importing any of them fails with an error that names the module.
- **Request and update hooks:**
  - `add_hook`, `pre_request_hook`, `post_request_hook`, `on_update_hook` and `on_updates_hook` never fire.
  - Python has no incoming-message hook; use a JS plugin with `onIncoming`.
- **Menus other than the message menu:** `DRAWER_MENU`, `MAIN_MENU`, `CHAT_ACTION_MENU` and `PROFILE_ACTION_MENU`
  register without an error but appear nowhere.
- **`on_app_event`:** never called.
- **Custom UI:** no views, no dialogs built from Android classes, no drawing of your own. Use settings rows and toasts,
  and change the client's look only through `alkugram_ui` (below).
- **Python language:** these are unavailable:
  - `try/finally`: use `try/except`;
  - `async`/`await`;
  - `subprocess`, `socket`, `ctypes`, `shutil`, `os.system`;
  - file writes;
  - `dict(another_dict)`: pocketpy's `dict()` takes only a list of pairs, so copy key by key
    (`copy = {}` then `for k in d: copy[k] = d[k]`).
- **Blocking:** `requests` and `time.sleep` block the plugin thread, which the send hook shares. Do network work from
  a menu item or a `Timer`, not inside `on_send_message_hook`.


### Changing the interface: `alkugram_ui`

A plugin cannot draw on the client's screens itself, but it can turn on looks the client draws natively and pass them
settings. Nothing is stored: everything a plugin turns on goes away when it is turned off or deleted, or when the app
relaunches, even if `on_plugin_unload` forgets to undo it. Colours are `"#RRGGBB"`, `"#AARRGGBB"` or `0xRRGGBB`.

| Platform | Status |
|---|---|
| iPhone | build 281 and later (not the App Store build) |
| Android | build 65 and later: particles, screen filter, flow, NewYear snow and decorations, `keep_alive`. `set_options` is accepted but does nothing yet. Older Android builds have only `set_festive` / `clear_festive`, so check other functions with `hasattr(alkugram_ui, "set_particles")` |

```python
try:
    import alkugram_ui
except Exception:
    alkugram_ui = None
```

- **Particles:** `set_particles(kind="hearts", emoji=None, count=40, speed=1.0, size=1.0, opacity=0.9, colors=None,
  wind=0.0, rise=False, spin=True, area=0)` and `clear_particles()`.
  - `kind`: `snow`, `hearts`, `stars`, `confetti`, `leaves`, `petals`, `bubbles`, `sparkles` or `emoji`.
  - `emoji="🎃👻"` picks one emoji per particle and implies `kind="emoji"`.
  - `count` is 1–200; `speed` and `size` are multipliers; `opacity` is 0–1; `colors` replaces the kind's own colours.
  - `wind` is sideways drift in points per second; `rise=True` floats them up instead of down.
  - `area`: 0 everywhere, 1 chats only, 2 chats and the chat list.
- **Screen filter:** `set_screen_filter(tint=None, tint_alpha=None, vignette=0.0, grain=0.0)` and
  `clear_screen_filter()`. A tint (0–0.8 alpha, 0.15 by default), a vignette (0–1) and film grain (0–1) over the whole
  interface. Touches pass through.
- **Flow:** `set_flow(colors=None, alpha=0.18, speed=1.0)` and `clear_flow()`. A flowing, shimmering gradient over the
  whole interface: `colors` is a list of 1–6 colours (`None`: violet, pink, cyan, blue), `alpha` 0–0.6 how strongly it
  shows, `speed` 0.1–5. Touches pass through.
- **NewYear Interface:** `set_festive(values)` and `clear_festive()`. Falling snow plus garlands, snow caps, icicles and
  frost on the tab bar, glass buttons, input field, profile buttons and avatar. The value keys and their meaning are
  those of the `atmospheric_snow` plugin: `snow_enabled`, `snow_area`, `navbar_enabled`, `glass_pills_enabled`,
  `profile_enabled`, `decor_style`, `garland_palette`, `active_glow`, `density`, `speed`, `wind`, `snow_style`,
  `snow_size`, `snow_opacity`, `snow_color`.
- **Client options while the plugin runs:** `set_options(dict)` and `clear_options()`. The user's own settings stay
  as they are and come back when the plugin goes away. Only one plugin's options apply at a time: the last
  `set_options` call wins. iPhone only: on Android the call is accepted and ignored, so the plugin still loads.
  - On/off options: `hide_stories`, `hide_group_avatars`, `unread_count_on_avatars`, `show_seconds`,
    `show_message_ids`, `show_deleted_mark`, `dim_deleted`, `show_edited_mark`, `hide_tab_bar_search`,
    `hide_wallet`, `island_caption`, `disable_bot_widgets`.
  - Numbers: `island_style`, `unread_button_mode` (0 everywhere, 1 private chats, 2 groups and channels, 3 nowhere),
    `long_text_mode`.
  - `tab_bar_items`: a list of `"chats"`, `"contacts"`, `"calls"`, `"settings"`, `"news"` or `"p:<peer id>"`.
- **Background:** `keep_alive(enabled=True, always=False, limit_minutes=0)`, the same as JS `AlkuGram.keepAlive`
  (section 1).
- **`clear_all()`** turns everything above off, `keep_alive` included. **`is_available()`** returns `True`.
- **From JavaScript:** `AlkuGram.ui.setParticles(values)`, `setFilter(values)`, `setFlow(values)` and
  `setFestive(values)`, each with a `clear…()` (`clearParticles`, `clearFilter`, `clearFlow`, `clearFestive`). `values`
  is an object with the Python keyword names: `{ kind: "snow", count: 60, wind: 20 }`,
  `{ tint: "#203040", tint_alpha: 0.2, vignette: 0.3 }`, `{ colors: ["#7F00FF", "#00D1FF"], alpha: 0.2 }`. They
  belong to the plugin and go away with it. Check `if (AlkuGram.ui.setParticles)` first.
- **What does not exist yet:** the accent colour, chat wallpaper, tab icons and dialogs with buttons. Ask for them as
  client features.

### Lifecycle guarantees (iPhone 280+)

- Timers (`run_on_queue`, `run_on_ui_thread`, `threading.Timer`) and `send_request` callbacks belong to the plugin
  that started them. Turning the plugin off or deleting it cancels them, and queued ones never run.
- A deleted plugin's settings are removed, and a settings page left open cannot write them back. Its menu items stop
  working at once.
- On both platforms (Android 65+), turning a plugin off, reloading or deleting it also removes the interface effects
  it turned on, its music-player set-up, its open Loom screens and its keep-alive request.

### The music player: `AlkuGram.player` (JS) and `alkugram_player` (Python)

Plugins can restyle the Telegram music player, add buttons to it, follow what plays, and connect music services
whose tracks then play in the Telegram player as a queue. JavaScript and Python have the same API (JS uses camelCase,
Python snake_case). Everything a plugin sets up here (style, buttons, listener, services, its playlist) goes away when
the plugin is turned off, reloaded or deleted, even if it never cleans up.

| Platform | Status |
|---|---|
| iPhone | build 290 and later |
| Android | build 65 and later: everything below except service tabs on the bottom bar (`add_tab` shows a toast) and the accent colour in the mini player. Older builds: wrap the import in `try/except` (Python) or check `AlkuGram.player` exists (JS) |

`info()` is `{"providers": True, "app_store": False}`, on Android with `"platform": "android"` too. The App Store build
has no plugins, so there is nothing to check for there.

**Look.** `set_style(accent=None, background=None, background_alpha=None, button_style=None, text_color=None,
cover_radius=None, gradient=None, flow_speed=None, cover_animation=None)` / JS `setStyle({accent, background,
backgroundAlpha, buttonStyle, textColor, coverRadius, gradient, flowSpeed, coverAnimation})`, and `clear_style()` (JS:
`clearStyle()`).
- `accent`: the progress bar, play button and active buttons, also in the mini player (iPhone; Android leaves the
  mini player as it is).
- `background`: `"cover"` (the cover's colour, default), `"theme"` (plain blur), a colour, or `"flow"`: a flowing,
  shimmering gradient of `gradient` (a list of 1–6 colours) at `flow_speed` (0.1–5); `background_alpha` 0–1.
- `button_style`: `"default"`, `"filled"`, `"outline"` or `"minimal"`; `text_color`: titles and icons;
  `cover_radius`: the large cover's corners in points.
- `cover_animation`: `"pulse"`, `"spin"` (a round cover turning like a record), `"float"` or `"none"`; it runs only
  while music plays.
- The last plugin to call it wins. Colours are `"#RRGGBB"`, `"#AARRGGBB"` or `0xRRGGBB`.

**Buttons** in the row under the cover: `add_button(id, title, on_click, icon=None)` / JS `addButton(id, title, onClick,
{icon})`, and `remove_button(id)` (JS: `removeButton(id)`). `on_click(track)` gets `current()["track"]` or `None`;
`icon` is an SF Symbol name such as `"heart"`. Calling `add_button` again with the same id relabels it. On Android the
buttons are chips in the full-screen player and items at the top of the player's menu; an icon name containing `heart`
shows a heart, any other a generic icon.

**Events.** `on_event(fn, position=False)` / JS `on(fn, {position})`, and `off_events()` / JS `off()`.
- `fn(event, data)`; `event` is `"track"` (another track started), `"play"`, `"pause"`, `"stop"`, and, with
  `position=True`, `"position"` once a second while playing.
- `data`: `{"track": {...}, "playing", "position", "duration", "rate"}`.
- `track["source"]` is `"telegram"` (with `title`, `performer`, `duration`, `chat_id`, `message_id`) or `"plugin"`
  (the dict the plugin gave, plus `plugin` and `provider`).

**Control.** `current()` (the state above, or `None`), `play()`, `pause()`, `toggle()`, `next()`, `previous()`,
`seek(seconds)`, `stop()`, `info()`.

**Music services.** A track is a dict: `{"id", "title", "performer", "duration" (s), "artwork" (image URL), "url"
(a direct audio file or stream: mp3, m4a, aac, wav), "headers" (dict sent with the audio request), "mime_type"}` plus
any keys the plugin wants to keep, such as a permalink. HLS (`.m3u8`) and DRM-protected audio do not play.
- `register_provider(id, name, search, resolve=None, icon=None)` / JS `registerProvider({id, name, search, resolve,
  icon})`. `search(query, page)` returns a list of tracks; `page` starts at 0; return `[]` when there are no more; an
  empty query is the service's start page (trending, recommendations). Each call has 30 s. `resolve(track)` returns the
  track with `url` (and `headers`) for services whose links expire; it runs right before the track plays or is sent.
  Both run on the plugin's queue and may use `requests` (JS: `fetch`, and they may return a Promise).
  `unregister_provider(id)`.
- `open_search(provider_id=None, query=None)`: the app's search screen for the service. A tap plays the results as a
  queue; the paper plane sends a track to a chat. The full-screen player also gets a **Services** button that opens it.
- `add_tab(provider_id=None)` / `remove_tab(provider_id=None)` (JS `addTab` / `removeTab`): puts the service on the
  bottom bar as its own tab (its start page), if the bar has room (5 tabs at most besides Chats and Settings); the user
  can also add or remove it in Settings ▸ Bottom Bar, and it goes away with the plugin. iPhone only: Android shows a
  toast instead, so offer `open_search` too.
- `play_tracks(tracks, start=0, provider=None, open_player=True)` / JS `playTracks(tracks, {start, provider, open})`:
  plays the list as a Telegram playlist (queue, next/previous, mini player, lock screen).
- `send_track(track, peer=None, provider=None, on_result=None)` / JS `sendTrack(track, {peer, provider})` returns a
  Promise: downloads the file and sends it as audio. `peer` is a Bot API-style dialog id (as in `track.chat_id`; in JS
  not `chat.id`); without it the user picks the chat. The result is `{"ok": True, "chat_id": …}` or `{"error": "…"}`.
  Only send when the user asked for it.

**Logging in to a service.** `open_auth(url, callback_scheme, on_result, ephemeral=False)` / JS `openAuth(url,
callbackScheme, {ephemeral})` returns a Promise of the callback URL and rejects if the user cancels. It opens the
service's login page (OAuth); the user logs in there and the plugin receives `callback_scheme://…?code=…` (or
`#access_token=…`). Keep tokens in the plugin's settings, never ask for a password in a settings field. For a service
that redirects to a web page instead of an app scheme, pass that address (`"https://…/"`) as the callback: the login
stops at the first page starting with it and returns its full URL. On Android the login always opens in an in-app web
view. `open_url(url)` opens a page in Safari inside the app (iPhone) or the browser (Android).

```python
try:
    import alkugram_player
except Exception:
    alkugram_player = None

class Demo(BasePlugin):
    def on_plugin_load(self):
        if alkugram_player is None:
            return
        alkugram_player.set_style(accent="#FF2BD6", button_style="outline")
        alkugram_player.add_button("hello", "♡", lambda track: self.log(str((track or {}).get("title"))))
        if alkugram_player.info().get("providers"):
            alkugram_player.register_provider("demo", "Demo", self._search)

    def _search(self, query, page):
        return [{"id": "1", "title": "Song", "performer": "Artist", "duration": 180,
                 "url": "https://example.com/song.mp3", "mime_type": "audio/mpeg"}] if page == 0 else []
```

Full examples: `examples/audius_music.plugin` (a music service: search, trends, sending to a chat, a player button)
and `examples/player_theme.js` (theme presets, a “like” button, listening history).

**Which services fit.** Anything that hands out a direct audio file for a track works (Audius, a self-hosted
library, services whose API returns an mp3 link after login). Spotify and Apple Music do not give audio to third
parties: a plugin can use them for search, playlists and links (`open_url`) only. Respect each service's terms.

---

## 3. Rules for AI agents writing a plugin

1. **Check the client first.** Read `CLIENT_FEATURES.md`. If the client already does the task, say where to find it,
   and write a plugin only for what is left.
2. **Pick JavaScript** unless the user asks for an exteraGram `.plugin` or is porting one.
3. **Output one complete file** with the header. No placeholders like `YOUR_TOKEN`: put user-specific values on the
   settings page.
4. **Only call APIs listed above.** Don't invent methods, and log with `console.log`, not `AlkuGram.log`. For Telegram
   API calls, use real TL method names and fields.
5. **Avoid flagged patterns:** `eval`, `new Function`, base64-packed code, minified lines, hard-coded bot tokens,
   webhook URLs and IP addresses. The safety check flags all of these (section 4).
6. **Show errors** with `AlkuGram.toast` (JS) or `BulletinHelper.show_error` (Python). Don't fail silently.
7. **Keep `onOutgoing` fast:** it runs while the user waits for the message to go out. For network work, return a
   Promise and set a timeout.
8. **Explain the plugin** in `@description`, especially when it uses the network or account methods.
9. **Be honest about limits.** If the task needs something the API lacks (custom drawing, other menus, request
   hooks), say so plainly and offer the closest version that works. Don't write code that silently does nothing.

---

## 4. What the safety check reports

| Level | Patterns |
| --- | --- |
| **Danger** (red warning) | `account.deleteAccount`; `auth.exportAuthorization` and login tokens; 2FA password methods; ending sessions (`auth.resetAuthorizations`, `account.resetAuthorization`, `auth.logOut`); changing the phone or email, or requesting login codes; payments, Stars and gift transfers; deleting channels or transferring ownership; a Telegram bot token; `api.telegram.org/bot`; webhook, ngrok and request-capture hosts; `eval` / `new Function`; Python `exec` / `eval` / `compile` / `__import__` / `marshal` / `pickle` / `importlib`; `subprocess` / `ctypes` / `socket` / `shutil` / `pty`; `os.system` / `popen` / `remove` |
| **Caution** | reading sessions; deleting messages or history; reading contacts; forwarding; profile or privacy changes; joining chats, inviting, admin rights; reading history (`messages.getHistory`, `getDialogs`, `search`); starting bots and mini apps; URLs with an IP address; paste and file hosts; long base64 blobs; long runs of `\x` / `\u` escapes; `atob` / `fromCharCode` chains; `sendMessage` to a hard-coded chat id; Python file writes; base64, zlib or rot13 decoding; a line over 2000 characters; `sendTrack` to a hard-coded chat id; a plugin that both sees messages (`onOutgoing`, `onIncoming`, a send hook, a message action in Python) and contacts a server |
| **Notice** | network access (`fetch`, `requests`); Telegram methods (`sendRequest`, `send_request`); logging in to a service (`openAuth`); registering a music service; no `@author`. The report also lists every server named in the code |

A legitimate plugin may still need a caution-level method; a history search plugin, for example, reads history. Say
so in `@description` so the user understands the warning.

---

## 5. Example: “keep the reply” in groups (JS)

```js
// @name Keep Reply
// @id keep-reply
// @version 1.0
// @description Keeps the reply bar after sending, so you can answer one message several times. Groups only.
// @author AlkuGram

AlkuGram.settings([
  { type: "switch", key: "groups_only", text: "Only in groups and channels", default: true }
]);

AlkuGram.onOutgoing(function (text, chat) {
  if (chat.replyToId === undefined) return text;
  if (AlkuGram.getSetting("groups_only", true) && chat.type === "private") return text;
  chat.keepReply = true;
  return text;
});
```
