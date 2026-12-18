# Main pack's window

![Two main pack's windows side by side: one showing the main pack, one showing a side pack picked in the row of packs](../images/main_pack_window.png)

A compact window for one pack at a time: the main pack, or a side pack picked in its row of packs. It works like the [Backpack](backpack.md) page's slots.

## Layout

| Part | Size |
|---|---|
| Frame | 2: a 1 thin line, and 1 of black at 85% outside it |
| Inside | 350 wide; 641 high with 13 slot rows, 221 with 3 |
| Head row | 6 below the inside's top, 24 high, 8 in from each side |
| Name | from the left, up to 4 before `Close`; bold 16 on a 21 line, `#F6EAB3`, 1 black shadow below |
| `Close` | 24 square, at the head row's right end |
| Packs row | 6 under the head row: 8 places, 40 slots, 2 apart |
| Line | 6 under the packs row: 1 of the thin line's color across the whole inside, 1 of black at 85% under it |
| Slots | 6 under the line: 40 slots, 2 apart, 8 across; 8 below the last row |

- No title bar and no `Pin`. The head row moves the window.
- The name is the shown pack's name, cut with an ellipsis when it does not fit.
- The packs row holds the side packs in the [packs column](backpack.md#layout)'s order. A place with no pack shows the game's empty-pack symbol.
- When the shown pack has more places than the rows show at 8 across, the eighth column gives way to the chain scrollbar, flush with the slots' right edge, and the slots flow into 7 columns. Otherwise all 8 columns show and there is no scrollbar.
- Where the shown pack has no places, the window's ground shows, with no slot boxes.
- The ground is the stone ground at `Pack Window Opacity` (60% at first, 75% when the [default layouts](../01_sizes_and_scale.md#default-layouts-by-screen-size) are on). The frame and the line stay solid. See [Grounds](../04_frames.md#grounds) and [Opacity](../04_frames.md#opacity).

## Pieces

| Piece | Used for |
|---|---|
| `tile_stone`, `tile_grain` | Ground |
| `winbtn_close` | `Close` |
| `slot_filled`, `slot_empty` | Slots and packs row places |
| `slot_selected` | Selected items; the side pack shown |
| `slot_drop` | Where a drag will land |
| `mark_protected` | Protected item or pack, while `Show Protected Items` is on |
| `scroll_chain_cap_up`, `scroll_chain_cap_down`, `scroll_chain_thumb`, `scroll_chain_track_tile` | Chain scrollbar |
| `menu_frame`, `menu_row`, `menu_arrow` | Item, pack and name menus |
| `tooltip` | Tooltips |

## Behavior

- **Opening.** The pack picture at the right of the target window (tooltip `Main Pack Window`) opens and closes it. Left open, it opens again at the next login; closed by the player, it does not. Only the main pack has this window.
- **Escape** never closes it. See [Stacking and Escape](../07_windows.md#stacking-and-escape).
- **Sizing.** By its top edge only, in whole slot rows, from 13 (the first size) down to 3. The bottom edge and the width never move, so it stays lined up with the target window. The rows are kept with its place, per character. It snaps like the other windows ([Snapping](../07_windows.md#snapping)).
- **Packs row.** A click on a side pack shows that pack's slots in place of the main pack's and marks its icon with `slot_selected`. A second click shows the main pack again; a click on another pack shows that one. A focus opens nothing. An item dropped on a pack goes into it. A right click on a pack: `Examine`, then `Protect Pack` or `Unprotect Pack`.
- **`Rename Pack`.** A right click on the name opens it; it renames the shown pack. The name becomes a field 24 high, as wide as the room up to `Close` and at most 162. Enter keeps the name; Escape or a click elsewhere keeps the old one; an empty name goes back to the default; at most 24 characters. Showing another pack ends the rename.
- **Slots.** Selection, dragging, tooltips and the item menu (with `Sort Pack`) act as on the [Backpack](backpack.md#behavior) page, with one selection for both. A Shift range runs along this window's slots only. See [Selection](../06_slots.md#selection) and [Dragging](../06_slots.md#dragging).
- The wheel scrolls the slots by one row.
- Feature pages: [Packs](../../guide/features/packs.md), [Inventory](../../guide/features/inventory.md), [Sort Pack](../../guide/features/sort_pack.md), [Protected items and packs](../../guide/features/protected_items.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/main_pack_window/`](../../layouts/windows/main_pack_window/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `main_pack` | [100%](../../layouts/windows/main_pack_window/main_pack.json), [80%](../../layouts/windows/main_pack_window/main_pack_80.json), [120%](../../layouts/windows/main_pack_window/main_pack_120.json) | [80%](../../layouts/windows/main_pack_window/main_pack_80.png), [100%](../../layouts/windows/main_pack_window/main_pack_100.png), [120%](../../layouts/windows/main_pack_window/main_pack_120.png) |

## From the game

Item icons with their underlays, the side packs' icons and the empty-pack symbol. See [Icons](../../guide/09_game_art.md#icons).
