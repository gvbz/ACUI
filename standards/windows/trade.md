# Trade

![Trade window: the other player's side at the left with four items, You at the right with three, your Trade arrow green after you accept, Clear All between the arrows and the slot boxes](../images/trade_open.png)

Trades items with another player. Each side offers items; the trade completes when both sides accept.

## Layout

No title bar. Not sized. The inside is exactly two rows of 11 whole slots wide at every Interface Scale step.

| Part | Place | Size |
|---|---|---|
| Inside | | 968 by 152 |
| Other player's slot box | 14, 80 | 468 by 62; 11 slots of 40, one every 42, from 4, 4 inside it |
| Line between the sides | 486, 0, full height | 1 wide, `#6E552E` |
| Your slot box | 487, 80 | 468 by 62 |
| Scrollbars | along each slot box's foot, only while it holds more than fits | 14 high |
| Other player's arrow | 426, 8, points right | 58 by 28 |
| Your arrow | 490, 8, points left | 58 by 28 |
| `Clear All` | 438, 42 | 96 by 32 |
| Close | 32 from the right, 8 down | 24 |

- Each side has its name, bold in `#E4E400`, centered above its box at 2, 17 high: the other player's name at the left, `You` at the right. Under it at 19: `Total Items: ` and the count in `#79D279`.
- Arrows are drawn shapes, not pieces: a body two thirds of the height with a head the full height, filled `#605E5A`, or `#46AA50` once that side has accepted. `Trade` in 12 on the body, `#B4B0A6` on the grey arrow and dark, `#0B1A0D`, on the green one.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `button_red` | `Clear All` |
| `list_box` | Slot boxes |
| `slot_filled`, `slot_empty`, `slot_selected` | Slots |
| `hscroll_chain_track_tile`, `hscroll_chain_cap_left`, `hscroll_chain_cap_right`, `hscroll_chain_thumb` | Slot boxes' scrollbars |
| `menu_frame`, `menu_row` | Right-click menu |
| `tooltip` | Item names and hover cards |

## Behavior

- Opens when a trade starts. Close ends the trade ([Stacking and Escape](../07_windows.md#stacking-and-escape)), and so does moving more than 5 m from the other player. Opens at the middle of the screen, low. It snaps.
- Drag items from the Backpack page, a pack window or the main pack's window onto the window to offer them. Several items or a whole pack go in, one item at a time; protected items in a pack stay out.
- Offered items show the game's offered mark in the Backpack and cannot be moved; the game's message says so.
- Your arrow is a button: press it to accept, press it again to take the accept back. It does nothing while both sides are empty. The other player's arrow only shows their state.
- `Clear All` empties both sides.
- Click an item to select it. Right click an item: `Examine`.
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/trade/`](../../layouts/windows/trade/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `items_filled` | [100%](../../layouts/windows/trade/items_filled.json), [80%](../../layouts/windows/trade/items_filled_80.json), [120%](../../layouts/windows/trade/items_filled_120.json) | [80%](../../layouts/windows/trade/items_filled_80.png), [100%](../../layouts/windows/trade/items_filled_100.png), [120%](../../layouts/windows/trade/items_filled_120.png) |
| `other_accepted` | [100%](../../layouts/windows/trade/other_accepted.json), [80%](../../layouts/windows/trade/other_accepted_80.json), [120%](../../layouts/windows/trade/other_accepted_120.json) | [80%](../../layouts/windows/trade/other_accepted_80.png), [100%](../../layouts/windows/trade/other_accepted_100.png), [120%](../../layouts/windows/trade/other_accepted_120.png) |
| `you_accepted` | [100%](../../layouts/windows/trade/you_accepted.json), [80%](../../layouts/windows/trade/you_accepted_80.json), [120%](../../layouts/windows/trade/you_accepted_120.json) | [80%](../../layouts/windows/trade/you_accepted_80.png), [100%](../../layouts/windows/trade/you_accepted_100.png), [120%](../../layouts/windows/trade/you_accepted_120.png) |

## From the game

- The other player's name, item icons with underlays and stack counts, and the game's offered overlay. See [Icons](../../guide/09_game_art.md#icons).
