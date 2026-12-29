---
name: alkugram-skin
description: Create, change, check and pack skins (`.alkuskin`) for the AlkuGram Telegram client on Android - colors of the whole app, message bubbles, chat background, corners, glass, font, tab icons, and the layout of Settings and of chat list rows (pages in the Loom UI language). Use when the user asks for an AlkuGram skin, скин, .alkuskin, a color scheme or custom look of AlkuGram on Android, or wants an exported skin edited or fixed. Not for plugins (new behaviour, `.js` / `.plugin`, see alkugram-plugin).
---

# AlkuGram skin author

A skin changes how AlkuGram for Android looks. It has two independent parts, and may have only one of them:

- **`style`** (build 70 and later): colors, message bubbles, chat background, corners, glass, font and tab icons of the
  **whole app**. A few lines in the manifest, no pages.
- **Pages** (build 69 and later): the layout of **Settings** and of **a row of the chat list**, written in Loom.

It is a small package without code that could reach the network or messages.

| File | Read it for |
| --- | --- |
| `STYLE.md` | The `style` section: every field, what the app derives by itself, tab icons |
| `SKIN_FORMAT.md` | The package, its limits, the data and views each screen gives, the names of rows and colors |
| `LOOM.md` | The language: a page, layout, what differs from SwiftUI, what Android doesn't do |
| `examples/sakura/` | A style only, no pages: both themes, gradients, two tab icons. Start here for a new look |
| `examples/compact/` | A small skin to start from: flat Settings, dense chat list, its own accent |
| `examples/ios/` | The pages of AlkuGram's own iOS skin: cards, chevrons, larger rows |
| `theme-keys.txt` | Telegram's names of single colors, for `keys` in a style |
| `alku.json` | The app's library, which pages are compiled against |
| `scripts/alkuskin.py` | Checks, packs and unpacks skins |

Read `STYLE.md` for colors and looks. Read the other two guides before writing a page: Loom isn't SwiftUI, and a page that
doesn't compile can't be imported.

## Workflow

1. **Is it a skin, and which part?**
   - colors, bubbles, chat background, corners, glass, font, tab icons: a `style`, no pages;
   - where things stand in Settings or in a chat row: a page;
   - new behaviour, buttons, automation: a plugin (`alkugram-plugin`);
   - the layout of the chat, the profile or other screens, a font of the user's own: a skin can't change them, say so;
   - iPhone or Mac: skins don't work there.

   For a color or a style the user can also do it without files: Settings ▸ Appearance ▸ Skin ▸ Create opens an editor.
2. **Start from an example** or from the user's file: `python3 scripts/alkuskin.py unpack their.alkuskin new-folder`. In the
   app, a long press on a skin's card exports it.
3. **Write the manifest**: a new `id`, `engine` 35, only the screens the skin changes (`[]` for none) and the `style`. When you
   change a skin the user already has, keep its `id` and raise `version`. Only a skin without a `style` that must also work in
   build 69 gets `engine` 24.
4. **Write both themes** in a style, `light` and `dark`. **In pages**, loop over what the app gives, never copy the user's rows
   into the page.
5. **Check after every change:**

   ```sh
   python3 scripts/alkuskin.py check my-skin
   ```

   It applies the app's import rules, warns about colors that don't read, and compiles the pages when `loom-compile` is
   installed; the message shows the one command that installs it. A skin without pages doesn't need it. Installing it is
   the user's choice: ask first. Without it, tell the user that the pages were not compiled and that the app will compile
   them on import. Fix errors and warnings.
6. **Pack:** `python3 scripts/alkuskin.py pack my-skin` writes `<id>.alkuskin`.
7. **Tell the user how to install it:** send the file to the phone and save it there, then Settings ▸ Appearance ▸ Skin ▸
   Import (with the Built-in skin the screen is called Chat Settings). To go back, choose another card.
8. **Say what you haven't seen.** You can't see the skin on a phone. Name the things to look at: long names, a dark and a
   light theme, unread badges, pinned chats, folder tags; for a style, a chat with replies and links in both kinds of
   bubbles. Ask for a screenshot if something looks off.

## Rules

- In pages, theme colors by name (`.text`, `.card`, `.secondary`…), so the page follows the skin's `style` and works in light
  and dark themes.
- Every row stays reachable: all kinds of rows are drawn, each opens with `alku.open(r.id)`, and a row is at least 44 high.
- Don't imitate the app's warnings or ask for codes, passwords or payments in a page.
- Use only pictures the user may share. Don't copy another app's logos or icons.
- Say plainly when a wish can't be done, and offer the nearest thing that can.
