# Shortcut Menu

![Shortcut Menu with three rows on page 2: head buttons Clear Page, minus, plus, Pin and Close at top right, page arrows and number at the left, slots with key labels, item, spell and function icons](../images/shortcut_menu_head.png)

Slots for items, spells, attacks, macros and functions, used by a click or a key. 12 slots in a row, 1 to 4 rows, 8 pages; all rows change with the page.

## Layout

At 100% and the menu's own scale 100%, on the [slot grid](../06_slots.md#the-grid):

| Part | Size |
|---|---|
| Slots | 40 by 40, 2 apart both ways, 12 in a row |
| Head | 6 above, 24 high, 6 above the slots |
| Sides and bottom | 8 |
| Page column (2 to 4 rows) | 20 wide, 4 left of the slots: up arrow at the top, number in the middle, down arrow at the bottom |
| Page column (1 row) | Left arrow, number, right arrow side by side, 3 apart |
| Window, 2 to 4 rows | 542 wide inside the border. 126, 168 or 210 high for 2, 3 or 4 rows |
| Window, 1 row | 84 high inside the border |
| Frame | The [thin border](../04_frames.md#the-thin-border) outside the window, then the stone ground |

Head buttons, right to left from the right end, 24 by 24 and 4 apart: `Close`, `Pin`, `Larger` (`+`), `Smaller` (`−`), `Clear Page`. The space left of them is empty and moves the window. `+` and `−` are bold 15, #E0C77E; at the scale limit #7D7A73.

- **Page number:** bold 14/16, #F9F9F3. **Slot line:** each slot has a 1 px line in #907854 on its outer pixels, corners rounded at 2, so the lines of neighbors are 2 apart. The slot's ground and looks are drawn inside the line.
- **Key label:** top right, 3 in from the slot's edge: bold 10/12 in #E0C77E on black at 80%, a box 12 high with 3 at each side of the text. Counts and marks as on any [slot](../06_slots.md#marks).

### Rows

Rows count from the bottom: the bottom row is `Row 1`.

![Shortcut Menu with one row: arrows and page number side by side at the left](../images/shortcut_bars_1_row.png)

![Shortcut Menu with two rows](../images/shortcut_bars_2_rows.png)

![Shortcut Menu with three rows](../images/shortcut_bars_3_rows.png)

![Shortcut Menu with four rows](../images/shortcut_bars_4_rows.png)

## Pieces

| Family | Used for |
|---|---|
| `tile_stone`, `tile_grain` | Ground, under black at 75% |
| `slot_empty`, `slot_filled` | Blank and filled slots: ready, hover, held |
| `page_arrow_up`, `page_arrow_down`, `page_arrow_left`, `page_arrow_right` | Page arrows: up and down for 2 to 4 rows, left and right for 1 row |
| `winbtn` | `Smaller` and `Larger`, the sign drawn as text |
| `winbtn_clear` | `Clear Page`; disabled on an empty page |
| `winbtn_pin`, `winbtn_pin_on`, `winbtn_close` | `Pin` off and on, `Close` |
| `attack_melee`, `attack_missile` | Attack slots, with the height's letter over them |
| `mark_protected`, `mark_autocast`, `mark_autocast_paused`, `mark_buff_idle`, `mark_spirit` | Marks: protected item, `Autocast` on and waiting, `Buff While Idle`, `Summon` with `Autofill Spirit` |
| `tooltip` | Tooltips |

## Behavior

- **Using a slot:** a click, or its key. Default keys: `1` to `=` for `Row 1`; the same keys with C held for `Row 2`, with V held for `Row 3`, with Alt for `Row 4`. Keys work for hidden rows too.
- **Pages:** the arrows, `Next Page` and `Previous Page` (the mouse's thumb buttons by default). Page 8 wraps to 1 and back. While the macro window is open the page cannot change and the arrows draw at half brightness.
- **Scale:** `Smaller` and `Larger` scale the menu alone, 80% to 200% in steps of 10, on top of [Interface Scale](../01_sizes_and_scale.md#interface-scale). The bottom left corner stays put.
- **`Clear Page`** asks `Clear All Shortcut Slots?` with `Clear Page` and `Cancel`, then empties every slot of the page, all four rows.
- **`Pin`:** only the slots and the page column stay; no head, border or ground. Holding Left Control shows them again. A press between pinned slots goes to the world. See [Pinning](../07_windows.md#pinning).
- **`Close`** hides the menu; slot and page keys do nothing then. It comes back by the target window's Shortcut Menu gem or `Toggle Shortcut Menu` (no default key), with its place, pin, scale and page.
- **Filling:** drop an item, a spell or another slot on a slot; two filled slots swap. Dragging a slot out clears it. See [Dragging](../06_slots.md#dragging).
- **Slot menu** (right click): `Examine` where the slot holds a spell or a carried item, then `Set Key...`, `Add Macro...` or `Edit Macro...`, `Clear Slot`. Function slots have `Edit Macro...` first, after `Examine`; `Auto Buff`, `Summon` and recovery slots add `Autocast`, and `Auto Buff` adds `Buff While Idle`. See [Right-click menus](../08_menus_and_tooltips.md#right-click-menus).
- **A running macro:** its slot pulses in #3CC850 between 10% and 30% every 2 seconds. A press on the slot or its key stops it.
- **Options** in `Shortcut Menu Options` on Settings, Game Play: `Shortcut Menu Rows` (3 at first), `Shortcut Menu Opacity` (20% to 100%, 75% at first; the ground only), `Show Target Effect Timers`, `Show Key Labels`, `Hide Blank Slots`, `Disable Dragging`, `Cooldown Timers`, `Shortcut Range Indicator`.
- Not sizable. Slots, page, scale, pin and shown state are kept per character and server.
- Feature pages: [Shortcut Menu](../../guide/features/shortcut_menu.md), [Macros and functions](../../guide/features/macros_and_functions.md), [Element Changer](../../guide/features/element_changer.md), [Missile weapons and ammunition](../../guide/features/missile_weapons_and_ammunition.md), [Auto Buff](../../guide/features/auto_buff.md), [Recovery](../../guide/features/recovery.md), [Summon](../../guide/features/summon.md), [Out-of-range shading](../../guide/features/out_of_range_shading.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/shortcut_menu/`](../../layouts/windows/shortcut_menu/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `1_row` | [100%](../../layouts/windows/shortcut_menu/1_row.json), [80%](../../layouts/windows/shortcut_menu/1_row_80.json), [120%](../../layouts/windows/shortcut_menu/1_row_120.json) | [80%](../../layouts/windows/shortcut_menu/1_row_80.png), [100%](../../layouts/windows/shortcut_menu/1_row_100.png), [120%](../../layouts/windows/shortcut_menu/1_row_120.png) |
| `1_row_pinned` | [100%](../../layouts/windows/shortcut_menu/1_row_pinned.json), [80%](../../layouts/windows/shortcut_menu/1_row_pinned_80.json), [120%](../../layouts/windows/shortcut_menu/1_row_pinned_120.json) | [80%](../../layouts/windows/shortcut_menu/1_row_pinned_80.png), [100%](../../layouts/windows/shortcut_menu/1_row_pinned_100.png), [120%](../../layouts/windows/shortcut_menu/1_row_pinned_120.png) |
| `2_rows` | [100%](../../layouts/windows/shortcut_menu/2_rows.json), [80%](../../layouts/windows/shortcut_menu/2_rows_80.json), [120%](../../layouts/windows/shortcut_menu/2_rows_120.json) | [80%](../../layouts/windows/shortcut_menu/2_rows_80.png), [100%](../../layouts/windows/shortcut_menu/2_rows_100.png), [120%](../../layouts/windows/shortcut_menu/2_rows_120.png) |
| `2_rows_pinned` | [100%](../../layouts/windows/shortcut_menu/2_rows_pinned.json), [80%](../../layouts/windows/shortcut_menu/2_rows_pinned_80.json), [120%](../../layouts/windows/shortcut_menu/2_rows_pinned_120.json) | [80%](../../layouts/windows/shortcut_menu/2_rows_pinned_80.png), [100%](../../layouts/windows/shortcut_menu/2_rows_pinned_100.png), [120%](../../layouts/windows/shortcut_menu/2_rows_pinned_120.png) |
| `3_rows` | [100%](../../layouts/windows/shortcut_menu/3_rows.json), [80%](../../layouts/windows/shortcut_menu/3_rows_80.json), [120%](../../layouts/windows/shortcut_menu/3_rows_120.json) | [80%](../../layouts/windows/shortcut_menu/3_rows_80.png), [100%](../../layouts/windows/shortcut_menu/3_rows_100.png), [120%](../../layouts/windows/shortcut_menu/3_rows_120.png) |
| `3_rows_pinned` | [100%](../../layouts/windows/shortcut_menu/3_rows_pinned.json), [80%](../../layouts/windows/shortcut_menu/3_rows_pinned_80.json), [120%](../../layouts/windows/shortcut_menu/3_rows_pinned_120.json) | [80%](../../layouts/windows/shortcut_menu/3_rows_pinned_80.png), [100%](../../layouts/windows/shortcut_menu/3_rows_pinned_100.png), [120%](../../layouts/windows/shortcut_menu/3_rows_pinned_120.png) |
| `4_rows` | [100%](../../layouts/windows/shortcut_menu/4_rows.json), [80%](../../layouts/windows/shortcut_menu/4_rows_80.json), [120%](../../layouts/windows/shortcut_menu/4_rows_120.json) | [80%](../../layouts/windows/shortcut_menu/4_rows_80.png), [100%](../../layouts/windows/shortcut_menu/4_rows_100.png), [120%](../../layouts/windows/shortcut_menu/4_rows_120.png) |
| `4_rows_pinned` | [100%](../../layouts/windows/shortcut_menu/4_rows_pinned.json), [80%](../../layouts/windows/shortcut_menu/4_rows_pinned_80.json), [120%](../../layouts/windows/shortcut_menu/4_rows_pinned_120.json) | [80%](../../layouts/windows/shortcut_menu/4_rows_pinned_80.png), [100%](../../layouts/windows/shortcut_menu/4_rows_pinned_100.png), [120%](../../layouts/windows/shortcut_menu/4_rows_pinned_120.png) |

## From the game

Item and spell icons, and the item counts. Attack slots use the `attack_melee` and `attack_missile` pictures. The rest: [../../guide/09_game_art.md](../../guide/09_game_art.md).
