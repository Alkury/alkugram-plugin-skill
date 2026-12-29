# Loom for AlkuGram skins

Loom looks like SwiftUI and isn't: expect the first guess to be wrong, and compile after every change. The compiler stops
at the first mistake and usually says what to write instead.

The full reference, for exactly the version in the app since build 70 (engine 35, commit `a6a0e2f`, MIT, Telegram):
https://github.com/TelegramMessenger/loom-rs/tree/a6a0e2f5fe340fbb8d957f76aa40f8be8737c182/manual/reference/language

A page for build 69 (`engine` 24) can't use what came later: `env.rtl`, `layoutDirection`, `flipsForRightToLeft`,
`backdrop`, `onMove`, `ticks`, `scroll.toRow`. The compiler doesn't warn about these.

## A page

```loom
title "Settings"
import alku

state sections = [] from alku.settings()   // the app's data, updated by itself
state open = false                         // the page's own state

func label(r) = r.value != "" ? "\(r.title), \(r.value)" : r.title

component Row(r) {
    HStack(spacing: 12) {
        Text(r.title).font(size: 17).lineLimit(1)
        Spacer()
    }.frame(height: 48).padding(h: 16).fillWidth().onTap { alku.open(r.id) }.accessibilityLabel(label(r))
}

ScrollView {
    VStack(spacing: 0) {
        for s in slice(sections, 0, 40) key s.id {
            for r, i in slice(s.rows, 0, 60) key r.id {
                if i > 0 { Divider() }
                Row(r: r)
            }
        }
    }.fillWidth()
}.background(.background)
```

- Declarations first, the view last. `component` is a reusable view, `func name(x) = …` a value.
- `for item, index in list key item.id { … }`. `if … { } else if … { } else { }`.
- Strings: `"text \(value)"`. Conditions: `a ? b : c`, `&&`, `||`, `!`.
- Only actions change states: the `{ … }` after `.onTap` and the like. `withAnimation(0.25) { open = !open }` animates.
- The page's states start over when the screen is built again.

## Instead of SwiftUI

| SwiftUI | Loom |
| --- | --- |
| `@State var x = 0` | `state x = 0` |
| `ForEach(items) { item in }` | `for item in items key item.id { }` |
| `.onTapGesture { }` | `.onTap { }` |
| `.foregroundColor(.red)` | `.color(.accent)` or `.color("#E53935")` |
| `.padding(.horizontal, 8)` | `.padding(h: 8)`; also `v:`, `top:`, `bottom:`, `leading:`, `trailing:` |
| `.frame(maxWidth: .infinity)` | `.fillWidth()`; `.grow()` for a share of a stack |
| `.multilineTextAlignment(.center)` | `.textAlign(.center)` |
| `.overlay(…)`, `.background(View)` | `ZStack(alignment: .topLeading) { … }` |
| `Image(systemName:)` | `Image("name")` with a picture of the skin or an app icon |
| `NavigationLink`, `.sheet`, `.onAppear` | None. `alku.open(…)` opens the app's screens |

## Layout and look

- Stacks: `VStack(alignment: .leading, spacing: 8)`, `HStack`, `ZStack`, `Spacer()`, `Divider()`. The default spacing is 8:
  write `spacing: 0` for rows.
- A frame **includes** the padding. Space outside a fixed frame is `.margin(…)`.
- Text: `.font(size: 17, weight: 500)`, `.lineLimit(1)`, `.textAlign(.center)`. Weights are numbers or `.medium`, `.semibold`, `.bold`.
  There are no named fonts (`.title`, `.body`) in AlkuGram: always give a size.
- Shapes: `.background(.card).cornerRadius(26).clip()`, `.border(.separator, 1)`, `.shadow(8)`,
  `.gradient(colors: [r.top, r.bottom], angle: 90)`, `Rect()`, `Circle()`, `Path("M0 0 …")`.
- Colors: `.accent`, `"accent@0.5"`, `"#RRGGBB"`, `"#light|#dark"`. Names: `SKIN_FORMAT.md`.
- Press: `.pressColor(.pressed)`, `.pressScale(0.97)`.
- Animation: `withAnimation(0.25) { … }`, `.animation(.spring)`, `.transition("fade")`.

## What Android doesn't do

These compile, but do nothing or look wrong in the app: the pointer (`hover…`, `cursor`), keys, swipe actions
(`.reveal`), `Scene3D`, and `Text` fields that should save something, since a page can't store data. Loom's
“Not yet” names (`blur`, `glass`, `mask`, `particles`, `Svg`, `Chart`…) don't compile: say so, don't imitate them.
Screen readers get the app's own Settings, but keep `.accessibilityLabel` on rows.

## Warnings

Fix them all. The usual ones: a `for` without a bound (use `slice(list, 0, 60)`), and `padding` after a fixed `.frame` (use
`.margin`).
