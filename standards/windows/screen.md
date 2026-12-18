# The whole screen

![The game screen at 3440x1440 in its default layout, cut at the left edge of the plugin bar: Shortcut Menu, status bar and vitals at bottom center, target window and Auxiliary Menu at bottom right](../images/screen.png)

The standing pieces of AC++ stay on screen during play. Each one is a window of its own, and each starts at the place the default layout gives it.

## Layout

Standing pieces, numbered as in the picture. The picture is cut at the left: the Compass (1) is at the top left of the screen and the main chat window (2) at the bottom left, left of the plugin bar.

| | Piece | Page |
|---|---|---|
| 1 | Compass | [compass.md](compass.md) |
| 2 | Main chat window | [chat.md](chat.md) |
| 3 | Plugin bar | [plugin_bar.md](plugin_bar.md) |
| 4 | Shortcut Menu | [shortcut_menu.md](shortcut_menu.md) |
| 5 | Status bar | [status_bar.md](status_bar.md) |
| 6 | Vitals | [vitals.md](vitals.md) |
| 7 | Target window | [target_window.md](target_window.md) |
| 8 | Auxiliary Menu | [auxiliary_menu.md](auxiliary_menu.md) |

The combat bar and the jump meter ([combat_bar.md](combat_bar.md)) show only in melee and missile combat and while jumping.

### Default layouts

There are four layouts, one per screen size. Each sets its own `Interface Scale`, Shortcut Menu scale, Compass ring size and `Chat Font Size` (Arial at every size).

| Screen | `Interface Scale` | Shortcut Menu scale | Compass ring | `Chat Font Size` |
|---|---|---|---|---|
| 1920x1080 | 80% | 130% | 290 | Medium |
| 2560x1440 | 90% | 140% | about 336 | Large |
| 3440x1440 | 100% | 140% | 367 | Large |
| 3840x2160 | 120% | 160% | 396 | Extra Large |

Places in the 3440x1440 layout, in design pixels from the nearest screen edges or from the vertical center line:

| Piece | Place |
|---|---|
| Compass | Top left, 9 from the left edge and 1 from the top |
| Main chat window | Bottom left corner |
| Plugin bar | Pinned. Snapped to the right side of the main chat window, at the bottom edge |
| Vitals | In one row on the bottom edge, 13 right of center, 1200 long |
| Status bar | On the vitals, 32 above the bottom edge, 13 right of center |
| Shortcut Menu | Pinned. 88 above the bottom edge, 5 left of center |
| Combat bar | Snapped on top of the Shortcut Menu, left edges lined up, as wide as the menu |
| Jump meter | Snapped on top of the combat bar, as wide |
| Auxiliary Menu | Bottom right corner |
| Target window | Right edge, 102 above the bottom: on the Auxiliary Menu |
| Main pack's window | Right edge, 175 above the bottom: on the target window |

The other layouts keep this arrangement, with these differences:

- **1920x1080 and 2560x1440:** the vitals hang under the status bar. The plugin bar's top lines up with the main chat window's top.
- **3840x2160:** the plugin bar's top lines up with the main chat window's top.

## Pieces

| Family | Used for |
|---|---|
| None of its own | Each piece's page lists what it draws |

## Behavior

- **Choosing a layout.** At the first start the client picks the layout for the screen and keeps that choice, so a later change of screen moves nothing. An exact match wins. Otherwise a screen 2.1 times as wide as high or wider gets 3440x1440. Other screens go by height: up to 1200 gets 1920x1080, up to 1600 gets 2560x1440, taller gets 3840x2160.
- **Resetting windows** chooses again, for the screen of that moment.
- **A saved place always wins** over the layout. The layout gives only the starting place, size and state (pinned, snapped, own scale).
- **Narrower screens:** the vitals, the status bar and the Shortcut Menu stay between the main chat window with its plugin bar and the Auxiliary Menu. The vitals get no longer than that room.
- **Places keep their shape** on other screens and at every `Interface Scale`: each place is a distance to the nearest edges, or to the center line.
- Moving, snapping and pinning: [Moving and sizing](../07_windows.md#moving-and-sizing), [Snapping](../07_windows.md#snapping), [Pinning](../07_windows.md#pinning). Hiding everything: [Hide UI](../07_windows.md#hide-ui). Sizes: [Default layouts by screen size](../01_sizes_and_scale.md#default-layouts-by-screen-size).
- Feature pages: [Interface layout](../../guide/features/interface_layout.md), [Hide UI](../../guide/features/hide_ui.md), [Turning AC++ on and off](../../guide/features/turning_on_and_off.md).

## Layout data

The four default layouts as data, in [`layouts/defaults/`](../../layouts/defaults/): the options each sets and, for every window, its place on that screen, whether it shows from the start, and how it keeps its place on other screens. [How to read the files](../../layouts/README.md#the-default-layouts).

| Screen | Layout file | Plan |
|---|---|---|
| 1920x1080 | [default_1920x1080.json](../../layouts/defaults/default_1920x1080.json) | [default_1920x1080.png](../../layouts/defaults/default_1920x1080.png) |
| 2560x1440 | [default_2560x1440.json](../../layouts/defaults/default_2560x1440.json) | [default_2560x1440.png](../../layouts/defaults/default_2560x1440.png) |
| 3440x1440 | [default_3440x1440.json](../../layouts/defaults/default_3440x1440.json) | [default_3440x1440.png](../../layouts/defaults/default_3440x1440.png) |
| 3840x2160 | [default_3840x2160.json](../../layouts/defaults/default_3840x2160.json) | [default_3840x2160.png](../../layouts/defaults/default_3840x2160.png) |
