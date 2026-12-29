# The `style` section: the look of the whole app

For AlkuGram for Android, build 70 and later. `style` in `manifest.json` sets colors, message bubbles, the chat background,
glass, message corners, the font and the tab icons on every screen. A skin with a `style` needs no pages: leave `screens`
empty and every screen stays the app's own, in the skin's colors. This is the right start for most wishes.

```json
{
  "id": "sakura", "name": "Sakura", "version": 1, "engine": 35, "screens": [],
  "style": {
    "light": {
      "accent": "#D6457B", "background": "#FBEFF3", "card": "#FFFFFF",
      "bubbleOut": ["#E8608F", "#C2559E"],
      "wallpaper": ["#FAD4E0", "#F7E3D4", "#E9D3F2", "#FBE9EF"]
    },
    "dark": {
      "accent": "#FF7FAA", "background": "#1A1116", "card": "#271A21", "bubbleIn": "#33232C",
      "bubbleOut": ["#A83E6B", "#7A3C86"],
      "wallpaper": "night.jpg"
    },
    "bubbleRadius": 17,
    "glass": { "opacity": 70, "border": true },
    "font": "rubik",
    "tintTabs": true
  }
}
```

Everything is optional. What the skin leaves out stays as the user has it.

## Colors: `light` and `dark`

`light` is used while the user's theme is a light one, `dark` while it is dark. Without `dark` the dark theme keeps its own
colors, so write both. Colors are `#RRGGBB`.

| Name | What it colors | When it is left out |
| --- | --- | --- |
| `accent` | Buttons, links, switches, counters, the selected tab | The theme's |
| `onAccent` | Text and icons on the accent | Black or white, whichever reads |
| `background` | Behind the cards, the top bar | Darker than `card`, or the theme's |
| `card` | Cards, lists, sheets | Lighter than `background`, or the theme's |
| `text` | Main text | The theme's, or black or white when it wouldn't read |
| `secondary` | Subtitles, dates | Between `text` and `card` |
| `separator` | Lines between rows | Close to `card` |
| `bubbleIn`, `bubbleInText` | Incoming messages | `card`, or the theme's; black or white |
| `bubbleOut` | Outgoing messages: one color, or a list of 1–4 for a gradient | From `accent` |
| `bubbleOutText` | Text of outgoing messages | Black or white, whichever reads |
| `wallpaper` | The chat background: one color, a list of 1–4 for a gradient, or a picture's file name | The user's |
| `keys` | Single colors by Telegram's own names, see below | |

`accent` and `background` alone already make a whole theme. Add the others only when the result needs it. The rest of
Telegram's colors follow from these. Red for deleting, avatars, charts, calls and premium keep their colors.

- A gradient's text must read on each of its colors.
- Compare `accent` with both `card` and `background`: links and icons are drawn in it. A light accent for the dark theme and
  a darker one for the light theme work better than one for both.
- The AlkuGram Monochrome theme wins over a skin's colors. The skin doesn't change the user's theme: with another skin the
  old look is back.

### `keys`

For one thing that the names above don't reach: `"keys": { "chats_name": "#D6457B" }`. The names are in `theme-keys.txt`;
an unknown one and the app refuses the skin. Here a color may also be `#AARRGGBB`, with alpha first. `keys` win over
everything else, so use few: search the list for a word such as `chats_`, `actionBar`, `profile_`, and say that you
haven't seen the result.

## The chat background

- A list of 2–4 colors is a soft gradient. Its first color also counts as the theme's plain chat color.
- A picture is a `.jpg` (up to 1.5 MB) or a `.png` (up to 512 KB) in the package, no side over 4096 pixels. Portrait, about
  1080×2400, is enough. The whole package stays under 2 MB, so two photos must be small ones.
- Messages must read over it: prefer calm pictures.
- When the user picks a chat background of their own, it wins until the skin is chosen again.

## Settings a skin sets

| Field | Values |
| --- | --- |
| `bubbleRadius` | Message corners, 0–17 |
| `glass.opacity` | 20–100, in percent |
| `glass.border` | `true` or `false` |
| `font` | `inter`, `rubik`, `golos`, `manrope`, `montserrat`, `nunito`, `opensans`, `raleway`, `exo2`, `comfortaa`, `jetbrains` |

These are the user's own settings. Choosing the skin sets them, leaving it puts the old values back. Another font can't be
added. When the font isn't on the phone yet, the app downloads it from Google Fonts, and it applies after a restart.

## Tab icons

PNG files in the package: `tab-chats.png`, `tab-news.png`, `tab-contacts.png`, `tab-calls.png`, `tab-settings.png`,
`tab-profile.png`. Tabs without a file keep the app's icon. Which tabs there are depends on the user's settings.

- Square, transparent around the shape, 96×96 or 112×112; over 512×512 the app ignores the file. They are drawn at 24 points
  (28 over the iOS design).
- By default they are repainted in the bar's colors, so only the shape counts. For icons with colors of their own set
  `"tintTabs": false`: then a selected tab differs only by its title and its background.

## In the app

*Create* on the Skin row copies the chosen skin and opens an editor: name, colors of both themes, bubbles, chat background,
corners, glass opacity and font. From the Built-in skin it makes one with a style only. Later: hold the card ▸ Edit. The
editor doesn't change `keys`, `glass.border`, tab icons or pages: those need the files, so export the skin, change them
and import it back.
