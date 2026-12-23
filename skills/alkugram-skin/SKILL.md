---
name: alkugram-skin
description: Create, change, check and pack skins (`.alkuskin`, pages in the Loom UI language) for the AlkuGram Telegram client on Android - how the Settings screen and the rows of the chat list look. Use when the user asks for an AlkuGram skin, скин, .alkuskin or a custom look of AlkuGram's Settings or chat list, or wants an exported skin edited or fixed. Not for plugins (new behaviour, `.js` / `.plugin`, see alkugram-plugin) or Telegram color themes.
---

# AlkuGram skin author

A skin changes how two screens of AlkuGram for Android (build 69 and later) look: **Settings** and **a row of the chat
list**. It is a small package of Loom pages and pictures, without code that could reach the network or messages.

| File | Read it for |
| --- | --- |
| `SKIN_FORMAT.md` | The package, its limits, the data and views each screen gives, the names of rows and colors |
| `LOOM.md` | The language: a page, layout, what differs from SwiftUI, what Android doesn't do |
| `examples/compact/` | A small skin to start from: flat Settings, dense chat list, its own accent |
| `examples/ios/` | The pages of AlkuGram's own iOS skin: cards, chevrons, larger rows |
| `alku.json` | The app's library, which pages are compiled against |
| `scripts/alkuskin.py` | Checks, packs and unpacks skins |

Read both guides before writing a page. Loom isn't SwiftUI, and a page that doesn't compile can't be imported.

## Workflow

1. **Is it a skin?** Only the look of Settings and of chat rows. Other wishes:
   - colors or wallpaper of the whole app: a Telegram theme;
   - new behaviour, buttons, automation: a plugin (`alkugram-plugin`);
   - the chat, the profile, the tab bar, fonts: a skin can't change them, say so;
   - iPhone or Mac: skins don't work there.
2. **Start from an example** or from the user's file: `python3 scripts/alkuskin.py unpack their.alkuskin new-folder`. In the
   app, *Create* copies the current skin and a long press on its card exports it.
3. **Write the manifest**: a new `id`, `engine` 24, and only the screens the skin changes. When you change a skin the user
   already has, keep its `id` and raise `version`.
4. **Write the pages.** Loop over what the app gives, never copy the user's rows into the page.
5. **Check after every change:**

   ```sh
   python3 scripts/alkuskin.py check my-skin
   ```

   It applies the app's import rules and compiles the pages when `loom-compile` is installed; the message shows the one
   command that installs it. Installing it is the user's choice: ask first. Without it, tell the user that the pages were
   not compiled and that the app will compile them on import. Fix errors and warnings.
6. **Pack:** `python3 scripts/alkuskin.py pack my-skin` writes `<id>.alkuskin`.
7. **Tell the user how to install it:** send the file to the phone and save it there, then Settings ▸ Appearance ▸ Skin ▸
   Import (with the Built-in skin the screen is called Chat Settings). To go back, choose another card.
8. **Say what you haven't seen.** You can't see the skin on a phone. Name the things to look at: long names, a dark and a
   light theme, unread badges, pinned chats, folder tags. Ask for a screenshot if something looks off.

## Rules

- Theme colors by name (`.text`, `.card`, `.secondary`…), so the skin works in light and dark themes.
- Every row stays reachable: all kinds of rows are drawn, each opens with `alku.open(r.id)`, and a row is at least 44 high.
- Don't imitate the app's warnings or ask for codes, passwords or payments in a page.
- Use only pictures the user may share. Don't copy another app's logos or icons.
- Say plainly when a wish can't be done, and offer the nearest thing that can.
