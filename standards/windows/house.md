# House window

![House window on the Buy tab with nothing added: Clear Item, Clear List and Buy House not available, the owner line and three requirement lines, an empty row of slots](../images/house_buy.png)

Buys a house or pays its maintenance at the covenant crystal outside it. The player gives the items the house needs, then pays.

## Layout

It has the [Vendor](vendor.md) window's frame, width, tab row, buttons and slot box. Not sized.

| Part | Place | Size |
|---|---|---|
| Inside | | 916 by 204 with up to three text lines; 22 taller for each line over three |
| Tab row | 0, 0, tabs from 8 down | tabs 34 high |
| Close | 9 from the right, 7 down | 24 |
| `Clear Item`, `Clear List` | 14, 48 and 14, 86 | 120 by 32 |
| `Buy House` or `Pay Maintenance` | 750, 48 | 150 by 32 |
| Text lines | right-aligned, ending 15 left of the button; first line's middle at 61 | one every 22 |
| Slot box | 14, 128, lower by 22 for each text line over three | 888 by 62; 21 slots of 40, one every 42 |
| Scrollbar | along the slot box's foot, only while it holds more than fits | 14 high |

Text lines:

- `Owner: ` then the owner's name in `#79D279`, or `None` in muted text (`#A8A49A`). A name too long for the room is cut with an ellipsis and shown whole in a tooltip.
- One line per requirement: `<given> / <required> <name>`, with thousands separators. `<given>` is `#79D279` when it reaches the required amount and `#E6C85A` while short.

### Maintenance

![House window on the Maintenance tab: Clear Item not available, Clear List, the owner line and one requirement met, Pay Maintenance, one item in the row of slots](../images/house_maintenance.png)

The same parts, with `Pay Maintenance` in place of `Buy House` and the upkeep's requirements.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `tab_section`, `tab_line` | Tab row and its line |
| `winbtn_close` | Close |
| `button_red` | Buttons; drawn disabled while a button can do nothing |
| `list_box` | Slot box |
| `slot_filled`, `slot_empty`, `slot_selected` | Slots |
| `hscroll_chain_track_tile`, `hscroll_chain_cap_left`, `hscroll_chain_cap_right`, `hscroll_chain_thumb` | Slot box's scrollbar |
| `menu_frame`, `menu_row` | Right-click menu |
| `tooltip` | Owner's whole name, item names and hover cards |

## Behavior

- Opens when the player uses the crystal. Tabs `Buy` and `Maintenance`. A tab change waits while a split waits or a question is open.
- Closes on Close, Escape, walking more than 9 m away, a [Vendor](vendor.md), [Loot](loot.md), [Trade](trade.md) or [Salvage](salvage.md) window opening, or the server's own close. Mouse look ends when it opens ([Mouse look](../07_windows.md#mouse-look)).
- Opens at the middle of the screen, low. It snaps.
- Drag items from the Backpack page, a pack window or the main pack's window onto the window to give them: one item, several, part of a stack (the split box), or a whole pack, whose protected items stay out.
- Click an item to select it. Double click it, or drag it out of the row, to take it out. Right click an item: `Examine`.
- `Clear Item` takes the selected item out; `Clear List` takes all out.
- `Buy House` or `Pay Maintenance` can be pressed only when the items given can pay and no split waits. Buying a landscape house, and paying the maintenance of another character's house, ask first ([Question windows](../07_windows.md#question-windows)).
- Feature pages: [House, barber and chess](../../guide/features/house_barber_chess.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/house/`](../../layouts/windows/house/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `buy` | [100%](../../layouts/windows/house/buy.json), [80%](../../layouts/windows/house/buy_80.json), [120%](../../layouts/windows/house/buy_120.json) | [80%](../../layouts/windows/house/buy_80.png), [100%](../../layouts/windows/house/buy_100.png), [120%](../../layouts/windows/house/buy_120.png) |
| `buy_ready` | [100%](../../layouts/windows/house/buy_ready.json), [80%](../../layouts/windows/house/buy_ready_80.json), [120%](../../layouts/windows/house/buy_ready_120.json) | [80%](../../layouts/windows/house/buy_ready_80.png), [100%](../../layouts/windows/house/buy_ready_100.png), [120%](../../layouts/windows/house/buy_ready_120.png) |
| `maintenance` | [100%](../../layouts/windows/house/maintenance.json), [80%](../../layouts/windows/house/maintenance_80.json), [120%](../../layouts/windows/house/maintenance_120.json) | [80%](../../layouts/windows/house/maintenance_80.png), [100%](../../layouts/windows/house/maintenance_100.png), [120%](../../layouts/windows/house/maintenance_120.png) |
| `maintenance_paid` | [100%](../../layouts/windows/house/maintenance_paid.json), [80%](../../layouts/windows/house/maintenance_paid_80.json), [120%](../../layouts/windows/house/maintenance_paid_120.json) | [80%](../../layouts/windows/house/maintenance_paid_80.png), [100%](../../layouts/windows/house/maintenance_paid_100.png), [120%](../../layouts/windows/house/maintenance_paid_120.png) |

## From the game

- The owner's name, the requirements and their names, and item icons with underlays and stack counts. See [Icons](../../guide/09_game_art.md#icons).
