# Vendor

![Vendor window on the Items tab: the Armor category, the selected item's name and price, Buy and Add to List, and the vendor's stock in a row of slots](../images/vendor.png)

Buys from and sells to a vendor. Three tabs: the vendor's stock, the list to buy and the list to sell.

## Layout

No title bar: the tab row is the window's head and moves it. The inside is exactly 21 whole slots wide at every Interface Scale step; it is not sized.

| Part | Place | Size |
|---|---|---|
| Inside | | 916 by 204 |
| Tab row | 0, 0, tabs from 8 down | tabs 34 high |
| Close | 9 from the right, 7 down | 24 |
| Slot box | 14, 128 | 888 by 62; 21 slots of 40, one every 42, from 4, 4 inside it |
| Scrollbar | along the slot box's foot, only while it holds more than fits | 14 high |
| Buttons | rows at 48 and 86 | 32 high |

### Items

- Category drop-down at 14, 48, 190 wide; up to 18 rows show, the rest scroll.
- Selected item's name, bold, in `#FFFF00`, centered from 218 at 48; the price line under it at 73, numbers in `#79D279`: `costs 1,890p (you have 2,000p)`. A vendor that takes another currency: `This item costs 1,890 <currency>. You have 2,000 <currency>.`
- `Buy` and `Add to List` at the right, 112.6 wide.
- Amount box, 294 by 63, under the selected item's slot: the item's name, a close box, a slider and a number field.

### Buying and Selling

- `Clear Item` and `Clear List` at the left (14), 120 wide.
- Two lines, right-aligned, numbers in `#79D279`: `Buying 3 items worth 1,200 Pyreals.` or `Selling 12 items worth 4,500 Pyreals.`, then `You have 2,000 Pyreals.`
- At the right, 120 wide: `Buy` and `Buy All`, or `Sell` and `Sell All`.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `tab_section`, `tab_line` | Tab row and its line |
| `winbtn_close` | Close |
| `drop_green`, `drop_green_list`, `drop_green_row` | Category drop-down |
| `button_red` | Buttons; drawn disabled while a button can do nothing |
| `list_box` | Slot box |
| `slot_filled`, `slot_empty`, `slot_selected` | Slots |
| `hscroll_chain_track_tile`, `hscroll_chain_cap_left`, `hscroll_chain_cap_right`, `hscroll_chain_thumb` | Slot box's scrollbar |
| `targetbar_frame`, `targetbar_close`, `slider_track`, `slider_handle`, `input_low` | Amount box |
| `menu_frame`, `menu_row` | Right-click menu |
| `tooltip` | Item names and hover cards |

## Behavior

- Opens when the player uses a vendor, closes with it; Close or Escape closes it and tells the server. It also closes when the character leaves the vendor's use range. Opens at the middle of the screen, low. It snaps.
- Right click an item on any tab: `Examine`. The wheel over the slot box scrolls three slots a notch.
- `Items`: click an item to select it and show its price. Only a click on an item sold in quantity opens the amount box; `Buy`, `Add to List` or a double click (which buys) use its amount and close it.
- Drag items from the Backpack page, a pack window or the main pack's window onto the window: they go on the `Selling` list; nothing is sold yet. Several items or a whole pack go in at once; protected items in a pack stay out.
- `Buying`: `Buy` or a double click buys the selected row's whole amount; `Buy All` buys the list. To change an amount, take the row out and add the item again. `Buy` with an item selected that is not on the list shows `That item is not in the buying list.` in the first line's place.
- `Selling`: `Sell` sells the selected row; `Sell All` sells the list. A double click, or a drag of a row out of the window, takes it off the list.
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/vendor/`](../../layouts/windows/vendor/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `buying` | [100%](../../layouts/windows/vendor/buying.json), [80%](../../layouts/windows/vendor/buying_80.json), [120%](../../layouts/windows/vendor/buying_120.json) | [80%](../../layouts/windows/vendor/buying_80.png), [100%](../../layouts/windows/vendor/buying_100.png), [120%](../../layouts/windows/vendor/buying_120.png) |
| `buying_filled` | [100%](../../layouts/windows/vendor/buying_filled.json), [80%](../../layouts/windows/vendor/buying_filled_80.json), [120%](../../layouts/windows/vendor/buying_filled_120.json) | [80%](../../layouts/windows/vendor/buying_filled_80.png), [100%](../../layouts/windows/vendor/buying_filled_100.png), [120%](../../layouts/windows/vendor/buying_filled_120.png) |
| `items` | [100%](../../layouts/windows/vendor/items.json), [80%](../../layouts/windows/vendor/items_80.json), [120%](../../layouts/windows/vendor/items_120.json) | [80%](../../layouts/windows/vendor/items_80.png), [100%](../../layouts/windows/vendor/items_100.png), [120%](../../layouts/windows/vendor/items_120.png) |
| `items_filled` | [100%](../../layouts/windows/vendor/items_filled.json), [80%](../../layouts/windows/vendor/items_filled_80.json), [120%](../../layouts/windows/vendor/items_filled_120.json) | [80%](../../layouts/windows/vendor/items_filled_80.png), [100%](../../layouts/windows/vendor/items_filled_100.png), [120%](../../layouts/windows/vendor/items_filled_120.png) |
| `selling` | [100%](../../layouts/windows/vendor/selling.json), [80%](../../layouts/windows/vendor/selling_80.json), [120%](../../layouts/windows/vendor/selling_120.json) | [80%](../../layouts/windows/vendor/selling_80.png), [100%](../../layouts/windows/vendor/selling_100.png), [120%](../../layouts/windows/vendor/selling_120.png) |
| `selling_filled` | [100%](../../layouts/windows/vendor/selling_filled.json), [80%](../../layouts/windows/vendor/selling_filled_80.json), [120%](../../layouts/windows/vendor/selling_filled_120.json) | [80%](../../layouts/windows/vendor/selling_filled_80.png), [100%](../../layouts/windows/vendor/selling_filled_100.png), [120%](../../layouts/windows/vendor/selling_filled_120.png) |

## From the game

- Item icons with underlays and stack counts; the vendor's categories in stock, its prices and currency. See [Icons](../../guide/09_game_art.md#icons).
