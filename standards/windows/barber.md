# Barber

![Barber window: Hair Style, Eyes, Nose, Mouth and Skin rows with arrows at the left, the color dial with its spots under them, the head's preview at the right with its two rotate arrows, the Suppress Crown option, Cancel and Apply](../images/barber.png)

Changes the character's hair, face and colors at a barber. Every control the game's barber has is here, on AC++ window parts.

## Layout

Title `Barber`, Close only. Not sized.

| Part | Place | Size |
|---|---|---|
| Inside | | 500 by 459 |
| Controls box | 16, 14 | 208 by 429 |
| Rows | labels at 18, from 20, one every 44 | 28 high |
| Row arrows | centered on 120.5 and 170.5 across, on the row's middle | 47 by 44 |
| Color dial and spots | 20, 236 | 200 by 204 |
| Preview box | 263, 13 | 200 by 200 |
| Rotate arrows | under the preview's two ends, at 220 | 60 by 54 |
| Heritage option | 255, 282 | up to 215 by 22 |
| `Cancel` | 263, 324 | 96 by 32 |
| `Apply` | 367, 324 | 96 by 32 |

- Both boxes are a black fill at 55% with a 1 line in `#8A6D3B`.
- Row labels in 16, `#F0CC7A`; the row whose colors the dial shows in `#FFF0A0`.
- Rows: `Hair Style`, `Eyes`, `Nose`, `Mouth`, `Skin`. `Nose` and `Mouth` are left out for heritages that have none. `Skin` has its arrows, always drawn not available.
- The heritage option shows only for the heritages that have one: `Suppress Crown`, `Earthbound` or `No Flame`.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `titlebar` | Title bar |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `check` | Heritage option |
| `button_red` | `Cancel`, `Apply` |

## Behavior

- Opens when the server starts the barber. Opens a little above the middle of the screen. It snaps.
- Row arrows step through that row's choices. A click on a row's label, or an arrow, makes the dial show that row's colors.
- Color spots: click one to choose it; a pointer marks the chosen spot. The dial's disk takes the chosen color. The shade handle in the dial sets the hair's or the skin's shade; eyes have no shade.
- Rotate arrows: a press turns the head until pressed again. A drag on the preview turns it too. The wheel zooms out and in; zoomed out, the head plays its idle animation.
- `Apply` sends the new look. `Cancel`, Close and Escape send the look unchanged, so the server ends the barber.
- Feature pages: [House, barber and chess](../../guide/features/house_barber_chess.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/barber/`](../../layouts/windows/barber/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `window` | [100%](../../layouts/windows/barber/window.json), [80%](../../layouts/windows/barber/window_80.json), [120%](../../layouts/windows/barber/window_120.json) | [80%](../../layouts/windows/barber/window_80.png), [100%](../../layouts/windows/barber/window_100.png), [120%](../../layouts/windows/barber/window_120.png) |

## From the game

- Row arrows (ready, hover, not available), rotate arrows (ready, hover, on), the dial's ring and disk, the color spots, the spot pointers and the shade handle are the game's own pictures. See [Whole windows of game art](../../guide/09_game_art.md#whole-windows-of-game-art).
- The heritage's choices, colors and option name, and the head's 3D preview.
