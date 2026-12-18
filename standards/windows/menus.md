# Right-click menus

![An item's menu on the Backpack page with the Sort Pack submenu open to the right: Item Type, Weight, Value](../images/item_menu.png)

A right click on an item, a slot, a spell, a chat line or a wiki page opens a small menu of what can be done with it. The general rules are in [Right-click menus](../08_menus_and_tooltips.md#right-click-menus).

## Layout

| Part | Size |
|---|---|
| Frame | 2 at each side |
| Row | 28 high; every row after the first has a 1 black line at its top |
| Text | Body text, 8 from the row's left |
| Content width | The longest text plus 36, at least 150 |
| Submenu arrow | At the row's right end; 28 of room is kept right of the text for it |
| Check mark | 10 wide in the text's color, with 6 after it; a menu with a switch row starts every text 16 later |

A row that does not apply is left out. A row that applies but cannot act now is drawn in `#7D7A73` and has no hover or held look.

## Pieces

| Family | Used for |
|---|---|
| `menu_frame` | The menu's frame and ground; also the Chat box's two lists |
| `menu_row` | Rows: ready, hover, held |
| `menu_arrow` | A row with a submenu; drawn mirrored when the submenu opens to the left |
| `check`, `hairline` | The Chat box's lists: their check boxes and divider |

## Behavior

- A row acts on release and closes the whole menu. Escape or a press outside closes it.
- Hovering a row with a submenu opens it to the right, its first row level with that row. With no room at the right it opens to the left, and its own submenus follow it there. Menus stay inside the screen.
- While a use is pending, a right click on an item cancels the use, then opens the menu.

### An item in a slot area

On the Backpack page, the main pack's window and the like. The rows, in this order:

| Row | Shown when |
|---|---|
| `Examine` | One item is selected |
| `Select All` | One item, not worn or protected, with more of exactly its kind in the packs |
| `Split Stack` | One item, a stack of 2 or more, not worn |
| `Move to Pack` | Always; the submenu lists the main pack, then each side pack by name, no foci |
| `Sort Pack` | The right-clicked item is in the main pack or a side pack; the submenu `Item Type`, `Weight`, `Value` sorts that pack. Not available while the pack is protected; while items are being moved the menu does not open |
| `Protect Items` | A selected item is not protected |
| `Unprotect Items` | A selected item is protected by its own mark |

![The main pack's window with an item's menu: Select All shown, the Sort Pack submenu open to the left](../images/sort_pack_menu.png)

A pack in the packs column: `Examine` (not on the main pack) and `Protect Pack` or `Unprotect Pack`; a focus has `Examine` alone. The loot window's items: `Examine`, `Loot Selected`, `Loot All`, `Move to Pack`. Vendor, trade, salvage and house items: `Examine` alone.

![A Shortcut Menu slot's menu: Edit Macro..., Set Key..., Clear Slot, Autocast, and Buff While Idle not available](../images/slot_menu.png)

### Other menus

- Shortcut Menu slot: `Examine` (a spell or a carried item), `Edit Macro...` or `Add Macro...`, `Set Key...`, `Clear Slot` (not available on an empty slot); a function slot has `Edit Macro...` first. A `Summon` slot adds `Autocast`; an `Auto Buff` slot adds `Autocast` and `Buff While Idle` (not available while `Autocast` is off); a switch row shows a check mark while on. Auxiliary Menu slot: `Examine`, `Set Key...`, `Clear Slot`.
- A spell in the Spellbook: `Examine`, `Add to Shortcut Menu`, `Remove from Spellbook`.
- A chat line: `Copy Selection` (only with a selection), `Copy Message`, `Copy Chat Window`.
- A wiki page: `Copy` (with a selection), `Add to Waypoint` (on coordinates).
- A row of the effects window: `Examine` alone.

![The Chat box's right-click list: Chat Window 1 to 4 as check boxes, a divider, Hide Chat Window Inputs](../images/chat_menu_windows.png)

### The Chat box's lists

Two lists in the menu's frame open 2 above the Chat box. A left click opens the chat destinations: 14 check boxes in two columns of seven. A right click opens `Chat Window 1` to `Chat Window 4`, a divider, and `Hide Chat Window Inputs`. Check rows are 22 apart, 10 in from the frame's outer edge. A click on a destination picks it and closes the list; a click in the windows list opens or closes that window at once and the list stays open.

- Feature pages: [Inventory](../../guide/features/inventory.md), [Packs](../../guide/features/packs.md), [Sort Pack](../../guide/features/sort_pack.md), [Protected items and packs](../../guide/features/protected_items.md), [Chat windows and filters](../../guide/features/chat.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/menus/`](../../layouts/windows/menus/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `drop_down_open` | [100%](../../layouts/windows/menus/drop_down_open.json), [80%](../../layouts/windows/menus/drop_down_open_80.json), [120%](../../layouts/windows/menus/drop_down_open_120.json) | [80%](../../layouts/windows/menus/drop_down_open_80.png), [100%](../../layouts/windows/menus/drop_down_open_100.png), [120%](../../layouts/windows/menus/drop_down_open_120.png) |
| `item_menu_with_submenu` | [100%](../../layouts/windows/menus/item_menu_with_submenu.json), [80%](../../layouts/windows/menus/item_menu_with_submenu_80.json), [120%](../../layouts/windows/menus/item_menu_with_submenu_120.json) | [80%](../../layouts/windows/menus/item_menu_with_submenu_80.png), [100%](../../layouts/windows/menus/item_menu_with_submenu_100.png), [120%](../../layouts/windows/menus/item_menu_with_submenu_120.png) |
