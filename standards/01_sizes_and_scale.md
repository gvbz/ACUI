# 1. Sizes and scale

## Design pixels

Every size in these standards is a design pixel: one screen pixel at 100% Interface Scale. At another scale a size becomes `round(design px × scale / 100)`, with a half rounded to the even number. Sizes are always whole screen pixels, so lines stay sharp.

Two pictures are made at sizes of their own: `mark_autocast` and `mark_autocast_paused` are 16 in set 140 and 18 in set 160, where the rule gives 17 and 19. Draw them at the size of the file.

## Interface Scale

- One setting scales the whole interface: `Interface Scale`, any whole percent from 80 to 120.
- No window is scaled by dragging.
- The Shortcut Menu alone has its own scale on top: 80 to 200% of the Interface Scale, in steps of 10%, set with `-` and `+` in its head and kept per character.

## Texture sets

`assets/` has the pieces in five sets: 80, 100, 120, 140 and 160. Each set is drawn for its scale; none is a resized copy of another.

| Interface Scale | Nine-slice boxes and tiles | Whole pieces: art, controls, slots |
|---|---|---|
| 80 to 87% | set 80 | resampled once from the next larger set, then drawn 1:1 |
| 88 to 112% | set 100 | the same |
| 113 to 120% | set 120 | the same |

- At exactly 80, 100 and 120% every piece comes from its own set and nothing is resampled.
- Between sets, a whole piece is resampled once from the next larger set when the scale changes, not on every frame. `heading_line` is the one whole piece that is not resampled: it comes from the frames' set.
- Sets 140 and 160 are used only by the Shortcut Menu's own scale. The menu is drawn at Interface Scale times its own scale, rounded. Its pieces come from the nearest of the five sets (the percent rounded to 20, a half upward) and are stretched from that set, never resampled.

## Art in a stretched box

Art that sits in the stretched middle of a nine-slice box is never stretched with the box.

- The arrow drawn in a drop-down's face and a menu row's submenu arrow keep their size: when the box is taller or shorter than the picture, rows are added or taken away above and below the arrow, never through it.
- A menu row's submenu arrow, `menu_arrow`, is sliced across the row's width: only the clear part left of the arrow stretches.
- The double rule on a page and a slider's track keep the height of their art, centered in their box, and stretch only along their length.

## Default layouts by screen size

A new profile gets a layout made for its screen. Each sets the scale and places every standing piece.

| Screen | Interface Scale | Shortcut Menu scale | Chat font size |
|---|---|---|---|
| 1920x1080 | 80% | 130% | 2 (Medium) |
| 2560x1440 | 90% | 140% | 3 (Large) |
| 3440x1440 | 100% | 140% | 3 (Large) |
| 3840x2160 | 120% | 160% | 4 (Extra Large) |

- The chat font is Arial in all four.
- In each layout the combat bar sits on top of the Shortcut Menu and the jump meter on top of the combat bar, both as wide as the menu.
- The layout is chosen once, at the first start, and again when the player resets the windows.
- A screen of another size takes the 3440x1440 layout when it is at least 2.1 times as wide as it is high. Otherwise it takes the 1920x1080 layout up to 1200 high, the 2560x1440 layout up to 1600 high, and the 3840x2160 layout above that.

## Fixed sizes worth knowing

| Thing | Size |
|---|---|
| Title bar | 40 high |
| Window frame | 4 |
| Slot | 40, 2 apart |
| Red button, text input | 32 high |
| Window button (`Close`, `Pin`) | 24 |
| Slider | 22 high; its handle 14 wide |
| List row | 32 |
| Menu row, value row | 28 |
| Tab | 34 high; the selected one's frame 35 |
| Scrollbar | 14 wide |
| Gem, regular | 38 |
| Gem, small | 28, placed 38 apart |
| Gem, target window | 26 |
| Main menu window | 880 by 700 outside, 872 by 692 inside |

The full list is in `assets/tokens.json`.
