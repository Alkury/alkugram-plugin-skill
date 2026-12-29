# AlkuGram skins: the package and what a page gets

For AlkuGram for Android: pages from build 69, the `style` section from build 70. iPhone and Mac builds don't import these
packages.

## The package

An `.alkuskin` file is a zip with a flat set of files:

| File | What it is |
| --- | --- |
| `manifest.json` | Required. |
| `settings.loom` | The Settings screen, when `screens` lists `settings`. |
| `chats.loom` | A row of the chat list, when `screens` lists `chats`. |
| `preview.png` | Optional. The picture on the skin's card, stretched to the card. |
| `row-5.png`, … | Optional pictures, see [Pictures](#pictures). |
| `tab-chats.png`, … | Optional tab icons, see `STYLE.md`. |
| `night.jpg`, … | Optional chat backgrounds that the `style` names, see `STYLE.md`. |

```json
{
  "id": "compact",
  "name": "Compact",
  "version": 1,
  "engine": 35,
  "screens": ["settings", "chats"],
  "palette": { "accent": "#7C5CFF" }
}
```

| Field | Rule |
| --- | --- |
| `id` | 1–41 characters of `a-z 0-9 _ . -`, first a letter or a digit. `builtin` and `ios` are taken. Importing the same id replaces the installed skin. |
| `name` | Up to 40 characters, shown on the card. |
| `version` | A whole number. Raise it with every change you share. |
| `engine` | The version of Loom the skin needs. Build 70 takes `24` to `35`, build 69 only `24`. Write `35`; `24` only for a skin without a `style` that must also work in build 69. The app writes `35` into the skins it exports. |
| `screens` | Any of `settings`, `chats`, or `[]`. A screen that isn't listed stays as the app draws it. |
| `style` | Optional: colors, bubbles, chat background, glass, font. See `STYLE.md`. |
| `palette.accent` | Optional `#RRGGBB`: the skin's `.accent` and `.badge` in Settings. Without it they follow the `style`, or the user's theme. It doesn't recolor the chat list. With a `style`, leave it out and set `accent` there for each theme. |

Limits: 64 files, 512 KB a file (a `.jpg` 1.5 MB), 2 MB unpacked. File names are up to 40 characters of `a-z 0-9 _ -` plus
`.loom`, `.png`, `.jpg` or `.json`. Any other file, or a page that doesn't compile, and the app refuses the package and says why.

**A skin can't:** change the layout of other screens, reach the network or files, read chats, send or delete anything, bring
its own fonts, or import other `.loom` files.

**When a page fails** while it runs, the app shows its own screen instead. Settings also keep the app's own look while
TalkBack is on.

**Built-in or iOS under it.** An imported skin works over the design chosen before it: header, tab bar, icons of the other
screens and the font come from there, as long as the `style` doesn't set them. Say which one the skin was made for.

## `settings.loom`

The page is the whole Settings screen under the status bar. `import alku` gives it:

```loom
state window = ["top": 0, "bottom": 0, "tabs": false] from alku.window()
state profile = ["name": "", "line": "", "status": false] from alku.profile()
state sections = [] from alku.settings()
```

| Source | Fields |
| --- | --- |
| `alku.window()` | `top`, `bottom`: points taken by the system bars and the tab bar. `tabs`: whether the screen is one of the main tabs. |
| `alku.profile()` | `name`; `line`: phone and username; `status`: whether there is an emoji status. |
| `alku.settings()` | A list of sections: `id`, `title` (often `""`), `rows`. |

A row:

| Field | What it is |
| --- | --- |
| `id` | For `alku.open(r.id)` and as the key. |
| `kind` | `row`; `action`: an accent-colored command; `account`: another signed-in account; `notice`: a Telegram reminder. |
| `title`, `value`, `fraction` | Texts. `fraction` is the end of an amount (`.50`): show it right after `value`. |
| `badge` | A short mark such as “NEW”, or `""`. |
| `icon` | The name for `Image(r.icon)`. |
| `top`, `bottom` | Colors for a gradient behind a white icon. |
| `plain` | `true`: the icon is already a full picture, draw it without a gradient or a color. |
| `tile` | `true`: the skin has its own picture for this row. |

The app decides which rows exist and their order: they depend on the account, the region and the settings. Loop over the
sections, never write a list of rows by hand. Every one of these needs a place in the page:

- all four kinds, `notice` as `Media("notice").fillWidth()`;
- an empty `title`, `value` and `badge`;
- a long title (`lineLimit(1)`, `Spacer()` before the value).

### Opening things

`alku.open(name)` in an action opens a row by its `id`, or one of:

| Name | Opens |
| --- | --- |
| `edit` | Editing the profile |
| `qr` | The QR code |
| `search` | The search of Settings |
| `photo` | What a tap on the profile photo does |
| `status` | The choice of an emoji status |
| `version` | What a tap on the version does |

Any other name does nothing. `emit(…)` reaches nobody.

### Views the app fills

| View | What it is |
| --- | --- |
| `Media("header")` | The app's own header: photo with the orbiting gifts, name, phone, the QR and Edit buttons. |
| `Media("avatar")` | The account's photo. |
| `Media("status")` | The emoji status. |
| `Media("account:\(r.id)")` | The photo of an `account` row. |
| `Media("notice")` | The reminder with its buttons. Give it only a width: it knows its height. |

### The header

Put `Media("header").fillWidth().id("header")` first in the `ScrollView`, with no size and no padding. The QR and Edit
buttons and the gifts are placed by the app against that header, and it folds into the top bar as the page scrolls.

A page can draw its own header from `Media("avatar")` and `alku.profile()` instead. Then there are no gifts and no colored
cover, but the app still puts its QR and Edit buttons in the top corners and shows the name in the top bar once the page is
scrolled. Keep the corners free: start with about `window.top + 60` of padding.

```loom
HStack(spacing: 14) {
    Media("avatar").frame(width: 64, height: 64).onTap { alku.open("photo") }
    VStack(alignment: .leading, spacing: 2) {
        Text(profile.name).font(size: 20, weight: .semibold).lineLimit(1)
        Text(profile.line).font(size: 14).color(.secondary).lineLimit(1)
    }
    Spacer()
}.padding(h: 16, top: window.top + 60, bottom: 14).fillWidth()
```

### Colors

Names the app gives; they follow the skin's `style` and the user's theme, light or dark:

`.text`, `.secondary`, `.background` (behind cards), `.card`, `.separator`, `.chevron`, `.pressed`, `.accent`, `.badge`,
`.badgeText`.

Any other name draws nothing. With a colored profile the app tints the page and gives white text, so use these names for
everything but the icons' own gradients.

### Strings

`l10n("version")` is the app's version line, `l10n("edit")`, `l10n("search")` and `l10n("qr")` are translated words. Other keys
are shown as they are written. Row titles come translated.

### Pictures

`Image("name")` takes `name.png` of the skin first, then the app's icon. The app has icons for every row (`r.icon`) and
`qr`, `search`, `chevron`.

A picture named like a row's `icon` replaces that row's icon and sets its `tile`. Pictures are drawn at **4 pixels a
point**: a 30-point tile is 120×120 px. `.color(…)` repaints the opaque pixels of an image.

| Picture | Row |
| --- | --- |
| `row-25` | Money (the wallet) |
| `row-34`, `row-35`, `row-36` | My Profile, Saved Messages, Recent Calls |
| `row-8`, `row-7` | Devices, Chat Folders |
| `row-5`, `row-3`, `row-6`, `row-2` | Notifications, Privacy, Data and Storage, Appearance |
| `row-9`, `row-37`, `row-38`, `row-40`, `row-41` | Power Saving, Background Activity, LARP, Bottom Bar, Restore Conversations |
| `row-10`, `row-39` | Language, Camera Control |
| `row-11`, `row-12`, `row-13`, `row-15`, `row-16` | Premium, Stars, TON, Business, Send a Gift |
| `row-17`, `row-18`, `row-23` | Ask a Question, FAQ, Telegram Features |
| `row-30`, `row-31`, `row-32`, `row-33` | Actions: emoji status, profile color, profile photo, add account |

## `chats.loom`

This page isn't drawn. It is measured three times — a plain row, a row with an author line, a row with folder tags — and
the app draws its own row at those places. So stories, custom emoji, swipes, selection and drafts keep working, and a row
costs nothing extra. It also means that `Text`, `Rect`, colors, taps and animations in this page have no effect.

```loom
state row = ["tags": false, "author": false] from alku.row()
```

Each part is a `Media` with a frame. Texts carry their size, and the message also the distance between its lines:
`Media("text:15:20")` is 15 points with lines 20 apart. The page is measured 400 points wide.

| Part | Needed | What the app takes from it |
| --- | --- | --- |
| `row` | yes | The height, 40–200. |
| `avatar` | yes | Left, top and width. It is a circle (a rounded square for groups with topics), at least 16. |
| `name:SIZE` | yes | The middle of its height, the size. |
| `date:SIZE` | yes | The distance from the right edge, the middle, the size. |
| `text:SIZE:LINE` | yes | **Left**, the middle of the first line, the size and the line distance. |
| `author:SIZE` | when `row.author` | The middle and the size of the sender's line. |
| `badge:SIZE` | yes | The distance from the right edge, the middle, the height, the size of the number. A pinned chat's pin goes there too. |
| `tags` | when `row.tags` | The top. |
| `line` | yes | Left and right ends of the separator. It is always at the bottom of the row. |

What follows from that:

- The name, the author and the message share one left edge, the one of `text`.
- The photo is on the left and the date and the badge on the right. A mirrored row isn't possible.
- A message without an author line takes **two lines**, so leave room for `text` top + 2 × line distance. With an
  author, it is the author and one line; with tags, one line and the tags.
- Text sizes are 8–32. Colors and fonts are the theme's.
- Place parts with `.margin(…)`. `padding` after a fixed `.frame` shrinks what is inside the frame.
