# 2. Tokens and manifests

## `assets/tokens.json`

One file of design values. Sizes are design pixels (pixels at 100% Interface Scale); colors are sRGB.

| Group | Holds |
|---|---|
| `scale` | The Interface Scale range, the texture sets, which set serves which scale, the rounding rule, the Shortcut Menu's own scale |
| `font` | The family, its weights, the height of its capitals |
| `text` | One entry per text style: size, line height, weight, letter spacing, color, shadow |
| `color` | Text colors, the thin line, the six ground colors, the hover card's colors |
| `spacing` | The spacing steps, page padding, gaps, tooltip padding and wrap width |
| `frame` | Frame and line widths, the thin border and how its rounded corner is mixed |
| `control` | Heights and sizes of every control |
| `slot` | Slot size, gap, and the pack window's padding |
| `window` | Fixed sizes of some windows |
| `opacity` | The opacity range |

A color named in a text style (`"color": "gold"`) is a key in `color`.

In `control`, `slider` holds `height` (the slider as laid out), `handle` (its handle's width), `travel_less` (what the handle's way is shorter than the slider), and the drawn sizes `track_drawn` and `handle_drawn_height`.

## `manifest.json`

Every set folder has one: `assets/100/manifest.json`, `assets/unused/100/manifest.json`, `assets/game/100/manifest.json`, and the same for the other sets. The five manifests of a group list the same pieces; only the pixel values differ.

```json
"titlebar": {
  "file": "titlebar.png",
  "draw": "nine-slice",
  "w": 300, "h": 40,
  "margins": [12, 0, 12, 0],
  "design": { "pad": 0, "margins": [12, 0, 12, 0] },
  "family": "titlebar",
  "state": null
}
```

| Field | Meaning |
|---|---|
| `file` | The PNG in the same folder |
| `draw` | `nine-slice`, `whole` or `tile` (section 3) |
| `w`, `h` | The picture's size in pixels, padding included |
| `margins` | Nine-slice only: left, top, right, bottom, in pixels of this picture, padding included |
| `design.pad` | Clear padding baked around the art on every side, in design pixels |
| `design.margins` | The margins in design pixels, without the padding |
| `family` | The control the piece belongs to |
| `state` | Which look of that control it is; `null` for a piece with one picture |
| `tint` | Only on some pieces: what the interface multiplies the picture by when it draws it |
| `link` | Only on chain tiles: the length of one chain link along the tile |

## Finding a piece

- **By name:** `<family>_<state>.png`. The button's hover picture is `button_red_hover.png`; a piece whose plain look has no suffix is listed with state `ready`.
- **By family:** read the manifest and group by `family`. That gives every state a control has without guessing names.
- **Signs on gems:** `sym_<name>_<off|on>.png` for a regular gem, `sym_<name>_sm_…` for a small one, `sym_<name>_xs_…` for the smallest.

Section 10 of the standards lists every piece.
