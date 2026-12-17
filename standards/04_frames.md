# 4. Frames

## The window frame

Every framed window uses one frame: `frame_thin`, 4 wide, drawn as a nine-slice. The main menu window uses it too.

- From the outside in, each leg is a gold line, then orange brown, dark brown and grey brown.
- Each corner has a small square flush with the frame's outer edge, turned so its lit edges face out. Corners are square.
- There is no black line outside the frame.
- The frame is drawn in three versions, one per set:

| Set | Band | Corner square | Corner legs |
|---|---|---|---|
| 80 | 3 | 6 | 15 |
| 100 | 4 | 7 | 19 |
| 120 | 5 | 8 | 23 |

`shadow_panel` is the soft shadow behind a framed window.

## The title bar

`titlebar`, 40 high, with a line under it two rows high: a bright row over a dark row. The same line is used under a header block inside a window, from frame to frame.

## The thin border

Windows without the frame have the thin border: a 1 px line in `thin_line` with a 1 px dark edge outside it. It is used by the chat windows, plugin bar, main pack's window, vitals, status bar, Shortcut Menu, Auxiliary Menu, combat bar, target window and the hover card.

- Every outer corner is rounded at 2 px; line and edge follow the curve.
- Where two such windows touch, each keeps its rounded corners.
- Boxes inside a window stay square.

## Thin lines

Every thin line inside a window is `thin_line`, 1 px at 100% and a whole pixel at every scale: lists, scroll boxes, insets, table head lines, the line of a pinned window.

## Bevel frames

Text inputs, drop-down lists, right-click menus and tooltips keep their own 2 px bevel frames (`input`, `drop_list`, `menu_frame`, `tooltip`).

## Grounds

| Window | Ground |
|---|---|
| Main menu window | The `Background Color` under `tile_stone` and `tile_grain`, over the whole inside and behind both tab rows, with `tile_cloud` clouding and a fade over the body below the tab rows |
| Main pack's window, Shortcut Menu, Auxiliary Menu | The stone ground with a 75% shade, following `Background Color` |
| Framed windows: examine, vendor, trade, loot, salvage, barber, question windows | The main window's stone |
| Chat windows | A plain ground, no stone |
| Status bar, combat bar, jump meter, vitals, target window, tooltips, plugin bar, Compass | Their own pieces |

On the main menu window a selected tab's face shows the ground with no line under it; an unselected tab's face is the ground with a 35% black tint.

## Opacity

- Opacity fades the background only. Text, icons, frames and lines stay solid.
- Three settings, each 20 to 100%: `Main Window Opacity`, `Pack Window Opacity`, `Shortcut Menu Opacity`.
- The main menu window's whole background fades evenly, tab faces included.
- The target window and question windows are always solid.
- A window's ground texture never moves when the window is pinned or its head is shown.
