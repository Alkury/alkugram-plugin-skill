# Porting plugins to AlkuGram (exteraGram / Android → iPhone and Android)

AlkuGram runs the same plugin on iPhone and Android, so “port it to iOS” means “make it run on AlkuGram”. Many
exteraGram plugins rely on its Java bridge into the Android client. AlkuGram has no Java bridge on either platform. This
file shows what carries over as is, what to rewrite, and what can't be ported. `PLUGIN_API.md` is the full API.

## 1. Triage first

Read the whole plugin and sort every part into one of three groups before writing anything:

| Group | Typical code | What to do |
| --- | --- | --- |
| **Runs as is** | `BasePlugin`, `create_settings` with `Header/Switch/Input/Selector/Text/Divider`, `on_send_message_hook`, `MESSAGE_CONTEXT_MENU` items, `send_request` with `TLRPC.TL_…`, `send_text`, `BulletinHelper`, `requests`, `get_messages_controller().getUser/getInputPeer`, `get_last_fragment().getDialogId()` | keep it |
| **Rewrite** | Java UI calls, Android threads, `AndroidUtilities.runOnUIThread`, incoming-message hooks, `jclass` for TL classes, file storage | use the substitutes in section 2 |
| **Can't port** | method hooks (`hook_utils`, `find_class(...).hook`), `pre_request_hook` / `post_request_hook` / `on_update_hook`, drawing over the client's screens, new buttons in the drawer, chat header or profile, changing how messages render | section 3 |

Then tell the user the result in one or two sentences: what will work, what will be dropped, and why. Ask before
dropping a part that is the plugin's main point.

## 2. Substitutes

| exteraGram / Android | AlkuGram |
| --- | --- |
| `from org.telegram.tgnet import TLRPC` and `TLRPC.TL_…()` | works as is (emulated) |
| `jclass("org.telegram.tgnet.TLRPC$TL_…")()` | `TLRPC.TL_…()` |
| `get_connections_manager().sendRequest(req, cb)` / `send_request(req, RequestCallback(fn))` | `send_request(req, fn)`; `fn(response, error)` |
| `AndroidUtilities.runOnUIThread(fn)` / `run_on_ui_thread(fn)` | `run_on_ui_thread(fn)` or `run_on_queue(fn)` |
| `threading.Thread(target=…)` doing network work | keep it; it runs on the plugin thread (queued, not parallel) |
| `threading.Timer(…).cancel()`, `Thread.join()` | they do nothing: check a flag of your own when the timer fires |
| message formatting (`params.entities`, HTML) | `params.entities` with `TLRPC.TL_messageEntity…`; `send_text(…, parse_mode="html")` (plain text without it) |
| `Toast`, `BulletinFactory`, `BulletinHelper.*` | `BulletinHelper.show_info/show_error/show_success` |
| `AlertDialog.Builder` (confirm, input) | a JS plugin with `AlkuGram.ui.confirm/prompt`, or a settings page with `Text(on_click=…)` and `Input` rows |
| A plugin's own screen built from Android views | a JS plugin with a Loom screen, `AlkuGram.ui.openLoom` (experimental: iPhone 294+, Android 65+) |
| `hashlib.md5/sha1/sha256(...).hexdigest()` | works as is |
| `AndroidUtilities.addToClipboard` | `android_utils.copy_to_clipboard(text)` |
| `MessageObject` fields (`messageOwner.message`, `getDialogId()`, `getId()`, `isOut()`) | the same names (section 2 of `PLUGIN_API.md`) |
| `NotificationCenter.didReceiveNewMessages` / update hooks for incoming messages | rewrite as a JS plugin: `AlkuGram.onIncoming(fn)` |
| `pre_request_hook` on `messages.sendMessage` | `on_send_message_hook` (text only), or JS `onOutgoing` |
| `ApplicationLoader.applicationContext.getSharedPreferences` / files | `self.get_setting` / `self.set_setting` (JS: `AlkuGram.storage`) |
| `os.path`, `open(…, "w")` | settings storage; there are no files |
| `LocaleController.getString(…)` | inline strings, Russian and English: `"…" if lang == "ru" else "…"` with a `Selector` for the language |
| `MessagesController.getInstance(account).getUser(id)` | `get_messages_controller().getUser(id)` |
| `UserConfig.getInstance(account).getClientUserId()` | `get_user_config().getClientUserId()` |
| `try: … finally: …` | `try: … except Exception as e: …` |

When the plugin needs an incoming-message hook or real dialogs, converting it to **JavaScript** is usually the
cleanest port: same behaviour, and the JS API has `onIncoming`, `ui.confirm`, `ui.prompt` and `fetch`.

## 3. What can't be ported, and what to offer instead

**Drawing over the client first goes to `alkugram_ui`.** A plugin that draws snow, confetti, hearts or a colour
overlay on Android views ports to `set_particles`, `set_festive`, `set_flow` or `set_screen_filter` (iPhone 281+,
Android 65+); one that flips client toggles (hide stories, seconds in time, tab order) ports to `set_options`, which
only iPhone applies (Android accepts and ignores it). A plugin that recolors the app on Android or restyles its Settings or
chat list is better made as a skin (the `alkugram-skin` skill). Keep the original settings keys and map them to the new values,
as `examples/atmospheric_snow_ios.plugin` does for the exteraGram NewYear Interface plugin. A plugin that keeps a
foreground service or wake lock to stay alive ports to `keep_alive` (JS `AlkuGram.keepAlive`).


- **Method hooks on client classes** (`hook_utils`, Xposed-style `before`/`after` hooks, `find_class`): there is no
  equivalent. Offer what the plugin's hook achieved through the API: a send hook, a menu action, a request.
- **Request and update hooks** (rewriting outgoing requests, hiding typing, blocking read receipts): not available.
  Several of these exist as native features; check `CLIENT_FEATURES.md` (Spy mode, Invisible mode, Saving in
  restricted chats, deleted-message marks and others) and point the user to the setting.
- **Interface changes** (snow, themes drawn over screens, new drawer items, buttons in chat headers, custom message
  layouts): plugins can't draw. Some popular ones are built into the client as native features: search
  `CLIENT_FEATURES.md` first. Otherwise say it needs a native feature in the client and that the request can go to
  the AlkuGram developers (@AlkuHelperbot). Don't ship a plugin that silently does nothing.

## 4. Port checklist

1. The header uses AlkuGram fields (`__id__`, `__name__`, `__description__`, `__author__`, `__version__`), or `// @…`
   lines for JS.
2. No `android.*`, `java.*` beyond the stand-ins, `hook_utils`, `jclass`, `dynamic_proxy` or `com.exteragram.*`
   imports are left.
3. No `try/finally` or file writes are left.
4. Every network call is outside the send hook, or (in JS) inside a Promise with a `timeout`.
5. Every error reaches the user through a toast.
6. `__description__` / `@description` says what was dropped from the original, if anything, and names any server
   the plugin talks to.
7. Nothing the safety check flags as danger is left without a reason given in the description (section 4 of
   `PLUGIN_API.md`).

## 5. Example: an exteraGram “copy message id” menu item

Original (Android only):

```python
from android_utils import run_on_ui_thread
from java import jclass
AndroidUtilities = jclass("org.telegram.messenger.AndroidUtilities")

class CopyId(BasePlugin):
    def on_plugin_load(self):
        self.add_menu_item(MenuItemData(menu_type=MenuItemType.MESSAGE_CONTEXT_MENU, text="Copy ID", on_click=self.copy))

    def copy(self, ctx):
        AndroidUtilities.addToClipboard(str(ctx["message"].getId()))
        run_on_ui_thread(lambda: BulletinHelper.show_success("Copied"))
```

AlkuGram (iPhone and Android):

```python
__id__ = "copy_message_id"
__name__ = "Copy Message ID"
__description__ = "Adds “Copy ID” to the message menu"
__author__ = "your_name"
__version__ = "1.0"

from base_plugin import BasePlugin, MenuItemData, MenuItemType
from android_utils import copy_to_clipboard
from ui.bulletin import BulletinHelper

class CopyId(BasePlugin):
    def on_plugin_load(self):
        self.add_menu_item(MenuItemData(menu_type=MenuItemType.MESSAGE_CONTEXT_MENU, text="Copy ID", on_click=self.copy))

    def copy(self, ctx):
        copy_to_clipboard(str(ctx["message"].getId()))
        BulletinHelper.show_success("Copied")
```
