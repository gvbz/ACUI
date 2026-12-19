# Loot

![Loot window for a corpse: the corpse's slot and empty pack places in the top row, the items in a row below with a scrollbar under them](../images/loot.png)

Shows the items in a corpse or chest and moves them to and from the character's packs.

## Layout

No title bar: the top row takes its place, with Close at its right. Sizes are inside the frame.

| Part | Place | Size |
|---|---|---|
| Inside | | 900 by 138 |
| Container's slot | 14, 12 | 40 |
| Pack places | from 68, 12, one every 42 | 40 each; 18 at the default width |
| Close | 862, 12 | 24 |
| Item box | 14, 62 | 872 by 62 |
| Item slots | 4, 4 inside the box, one every 42 | 40 each |
| Scrollbar | along the item box's foot, only while the row holds more than fits | 14 high |

- The item row shows as many slots as the shown pack holds, filled ones first, the rest empty.
- A container shows as many pack places as it can hold side packs: its packs first, the rest empty.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `slot_filled`, `slot_empty` | Container slot, pack places and item slots |
| `slot_selected` | The pack being shown; selected items |
| `slot_drop` | A pack place an item is dragged over |
| `list_box` | Item box |
| `hscroll_chain_track_tile`, `hscroll_chain_cap_left`, `hscroll_chain_cap_right`, `hscroll_chain_thumb` | Item row's scrollbar |
| `menu_frame`, `menu_row`, `menu_arrow` | Right-click menu and its `Move to Pack` list |
| `tooltip` | Item and pack names; item hover cards ([Hover card](../08_menus_and_tooltips.md#hover-card)) |

## Behavior

- Opens when the player opens a corpse or chest. Closes on Close, Escape, leaving the corpse's or chest's use range, or any other way the game closes it; the server is told on every close. Mouse look ends while it is open ([Mouse look](../07_windows.md#mouse-look)).
- Opens at the middle of the screen, low. It snaps.
- The left and right edges size it, by whole slots of 42 and never narrower than it opens. Each slot wider shows one more pack place.
- Click the container's slot or a pack place to show that pack's items.
- Wheel over the top row: one pack place a notch, when there are more than fit. Wheel elsewhere: the item row, three slots a notch.
- Items are selected as on the Backpack page: a click, Ctrl and Shift ([Selection](../06_slots.md#selection)).
- Double click an item: it goes to a stack it joins, or else into a pack with room.
- Right click an item: `Examine`, `Loot Selected`, `Loot All`, `Move to Pack`. `Loot All` takes the items being shown. `Move to Pack` lists `Main pack`, then the side packs by name. Several items go one at a time, each after the server's answer; a refusal stops the series and shows the server's message.
- Drag items out to the Backpack page, a pack window or the main pack's window. Drag one item, several, or a whole pack in.
- No tooltip on the container's slot or on an empty pack place.
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/loot/`](../../layouts/windows/loot/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `chest` | [100%](../../layouts/windows/loot/chest.json), [80%](../../layouts/windows/loot/chest_80.json), [120%](../../layouts/windows/loot/chest_120.json) | [80%](../../layouts/windows/loot/chest_80.png), [100%](../../layouts/windows/loot/chest_100.png), [120%](../../layouts/windows/loot/chest_120.png) |
| `chest_filled` | [100%](../../layouts/windows/loot/chest_filled.json), [80%](../../layouts/windows/loot/chest_filled_80.json), [120%](../../layouts/windows/loot/chest_filled_120.json) | [80%](../../layouts/windows/loot/chest_filled_80.png), [100%](../../layouts/windows/loot/chest_filled_100.png), [120%](../../layouts/windows/loot/chest_filled_120.png) |

## From the game

- Item and pack icons with their underlays, the empty pack place's picture, and the container's icon. See [Icons](../../guide/09_game_art.md#icons).
