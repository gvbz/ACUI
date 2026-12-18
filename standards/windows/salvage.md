# Salvage

![Salvage window: the red warning line, one item in a row of 18 slots, and the Salvage button at the right](../images/salvage.png)

Turns items into salvage with an Ust. The player puts items in, then presses `Salvage`.

## Layout

No title bar. Not sized.

| Part | Place | Size |
|---|---|---|
| Inside | | 900 by 106 |
| Warning line | 14, 12 | 21 high, up to 760 |
| Close | 862, 10 | 24 |
| Slot box | 14, 44 | 762 by 48; 18 slots of 40, one every 42, from 4, 4 inside it |
| Scrollbar | along the slot box's foot, only when more than 18 items are in | 14 high; the box is then 62 high |
| `Salvage` | 790, 52 | 96 by 32 |

The warning line reads `Warning: items in this panel will be destroyed.`, with `Warning:` bold 14 in `#F76657` and the rest in body text.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `list_box` | Slot box |
| `slot_filled`, `slot_empty`, `slot_selected` | Slots |
| `hscroll_chain_track_tile`, `hscroll_chain_cap_left`, `hscroll_chain_cap_right`, `hscroll_chain_thumb` | Slot box's scrollbar |
| `button_red` | `Salvage`; drawn disabled while the row is empty |
| `menu_frame`, `menu_row` | Right-click menu |
| `tooltip` | Item names and hover cards |

## Behavior

- Opens when the player uses an Ust. Close or Escape closes it. Opens at the middle of the screen, low. It snaps.
- Drag items from the Backpack page, a pack window or the main pack's window onto the window to add them. Several items or a whole pack go in at once; protected items in a pack stay out. The game's own rules decide what can be added, and its messages say why not.
- Items in the window show the game's offered mark on their icons in the Backpack and pack windows.
- Click an item to select it. Double click it, or drag it out of the window, to take it out.
- Right click an item: `Examine`.
- `Salvage` salvages everything in the row. Results arrive as chat lines.
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/salvage/`](../../layouts/windows/salvage/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `empty` | [100%](../../layouts/windows/salvage/empty.json), [80%](../../layouts/windows/salvage/empty_80.json), [120%](../../layouts/windows/salvage/empty_120.json) | [80%](../../layouts/windows/salvage/empty_80.png), [100%](../../layouts/windows/salvage/empty_100.png), [120%](../../layouts/windows/salvage/empty_120.png) |
| `items` | [100%](../../layouts/windows/salvage/items.json), [80%](../../layouts/windows/salvage/items_80.json), [120%](../../layouts/windows/salvage/items_120.json) | [80%](../../layouts/windows/salvage/items_80.png), [100%](../../layouts/windows/salvage/items_100.png), [120%](../../layouts/windows/salvage/items_120.png) |
| `items_filled` | [100%](../../layouts/windows/salvage/items_filled.json), [80%](../../layouts/windows/salvage/items_filled_80.json), [120%](../../layouts/windows/salvage/items_filled_120.json) | [80%](../../layouts/windows/salvage/items_filled_80.png), [100%](../../layouts/windows/salvage/items_filled_100.png), [120%](../../layouts/windows/salvage/items_filled_120.png) |

## From the game

- Item icons with underlays and stack counts, and the game's offered overlay. See [Icons](../../guide/09_game_art.md#icons).
