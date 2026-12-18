# Inventory

The `Backpack` page of the [main menu window](main_menu_window.md) shows the whole inventory at once: the character as worn, the worn items, and every open pack under its own heading. Items select like files on a computer, so several can be moved, given, sold or protected together, and each move goes to the server one at a time. Player's view: [Inventory](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#inventory), [Backpack page](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#backpack-page), [Selecting items](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#selecting-items), [Moving and using items](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#moving-and-using-items), [Marks on a slot](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#marks-on-a-slot), [Item menu](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#item-menu).

## Rules

### The Backpack page

- The packs column lists the main pack, then the side packs and foci in the character's order. A click on a pack opens or closes its block in the pack list. The first time, only the main pack is open. A focus holds nothing and has no block. Packs, renaming and the main pack's window: see [Packs](packs.md).
- Each open pack shows a heading and its items, slot after slot, with no gaps: the server keeps a pack's items packed to the front.
- The pack list scrolls with the wheel. The page grows by its bottom edge ([sized pages](../../standards/windows/main_menu_window.md#sized-pages)).
- **The model.** A click on the character model picks the outermost worn item on the body part under the pointer (head, chest, abdomen, upper arms, lower arms, hands, upper legs, lower legs, feet), selects it as a click on its equipment place would, and makes it blink on the model for 0.4 seconds. Weapons, shields, casters, jewelry, cloak, trinket and ammunition are never picked from the model; bare skin picks nothing.
- The large gems and the `Ratings` gems have their own pages: [Autopack](autopack.md), [Global Inventory](global_inventory.md), [Give Selected and Give All](give_selected_and_give_all.md), [Protected items and packs](protected_items.md), [Auto Combine and Recharge Equipment](auto_combine_and_recharge.md).

### Selecting items

| Action | Result |
|---|---|
| Click | The item alone is selected and becomes the anchor |
| Ctrl and click | The item is added or taken out; it becomes the anchor |
| Shift and click | The range from the anchor to this item, both included, replaces the selection; the anchor stays |
| Ctrl, Shift and click | The same range is added to the selection |
| Click on an empty slot, the empty ground of the pack list, or the model where it picks nothing; or Escape | The selection is cleared |
| `Select All` in the item menu | Every item of exactly that kind in every pack, open or closed |

1. The range runs in list order: on the Backpack page, the items of the open blocks, block after block in column order, slot after slot; in the main pack's window, that window's slots only. Shift with no anchor in that list (none, gone, or its block closed) acts as a plain click.
2. One selection covers the Backpack page and the main pack's window together.
3. A plain click also makes the item the game's selected object, so the target window shows it. When Ctrl and click takes the game's selected object out of the selection, the game's selection moves to the last item still selected, or is cleared.
4. A press on an item that is not selected selects it at once, so a drag that follows carries it.
5. Items that leave the inventory leave the selection. Closing every Backpack page and the main pack's window clears it.
6. While an item is being used on another (the game asks for a target), a click on an item is that use's target, never a selection or a drag. A right click cancels the use, then opens the menu.

### Moving items

1. A drag starts from a slot. A drag on a selected item carries the whole selection; on another item, that item alone; with Ctrl held, that item is added and the whole selection is carried.
2. The items are always handled in inventory order: packs in column order, slots in order, then worn items.
3. While dragging, the slot or place that would take the drop shows `slot_drop`. Nothing else shows it.

| Let go on | Result |
|---|---|
| A slot of an open pack | The items go in there: the first at that slot, the rest after it; the others shift. One item let go on a stack of the same kind (same item class, both stackable) joins that stack |
| A pack in the packs column, or a pack block's ground | Into that pack, at its end |
| The pack picture of the target window | One item: into the main pack. Several: as on the main pack in the column |
| An equipment place | Worn there, each item that can be worn at that place |
| The model | Worn wherever it goes. One mana stone, or one item that is used on a target, is used on the character instead. An item that cannot be worn shows the notice `That item cannot be equipped there.` |
| The ground (outside every window) | One item: the game's own drop. Several: asks `Drop Multiple Items?` (title `Drop Items`, buttons `Cancel` and `Drop`), then drops them one at a time |
| A creature or object in the world | One item: the game's own drop on it (a give, a use). Several: nothing |
| The vendor, trade, salvage or house window | Each item added there in turn |
| The loot or chest window | Each item moved into that container in turn |
| A Shortcut Menu slot | One item only: a slot for it ([Shortcut Menu](shortcut_menu.md)) |

4. **The series.** Each move is sent as one request; the next is sent after the server answered the one before, or after 4 seconds with no answer (12 seconds for a give, and for a move into a chest, where the character walks first). A move that cannot go when its turn comes (the item is gone, the pack is full, the item is offered in a trade) is skipped and the series goes on. An item offered in a trade is not moved and the game's inventory message `Remove that item from the trade before moving it.` shows.
5. While a series of more than one step runs, the pointer shows the game's busy cursor and the text "Moving Items: <n> of <total>" beside it (other series: `Giving Items`, `Adding Items`, `Dropping Items`, `Buying Items`). Both stay at least 0.3 seconds after the series started. A single move that has waited 0.3 seconds for its answer shows the busy cursor alone.
6. Escape stops a series after the step in progress. When fewer steps went than were planned, one chat line says so: "<n> of <total> items moved." (or given, dropped, added to the sell list, added to the trade, bought).
7. Only one series runs at a time. While it runs, item clicks, drags, menus and gives do nothing.

### Using items

- A double click uses the item as the game's own use does (wields, opens, eats, and so on).
- A second click that follows a click used as a use's target uses nothing.

### Split Stack

1. `Split Stack` opens a box 4 below the item's slot, its left edge on the slot's (above the slot when there is no room under it; shifted to stay on screen). It does not move.
2. The amount starts at half the stack, rounded down, and stays between 1 and the stack less 1. The slider and the number field set it; a field entry that is not a whole number keeps the last amount.
3. `Split`, or Enter in the field, splits that amount into a new stack at the end of the same pack, or at the end of the main pack when that pack is full. With no room in either, or while a series runs, `Split` is not available.
4. While the box is open, dragging that stack carries only the chosen amount: onto a slot it makes a new stack there, onto a stack of the same kind that many join it, onto a pack it goes to that pack's end (a new stack needs a free slot in that pack), onto the world the game's own drop of that many; onto equipment, nothing.
5. The box closes on `Split`, its close box, Escape, a press anywhere outside it, another item selected, the stack leaving the inventory, and when the window under it moves, scrolls, closes or is pinned.

### Marks on a slot

| Mark | When |
|---|---|
| `slot_selected` | The item is selected; in the packs column, the pack's block is open |
| `mark_protected`, bottom left | The item is protected, by itself or by its pack, and `Show Protected Items` is on. Never on a worn item. On a pack in the column: the pack is protected |
| Number, bottom right | The stack's count, for a stack of 2 or more |
| `slot_drop` | A drag would land here |

Layers and sizes: [Slots](../08_slots.md).

### Item menu

A right click on an item opens its menu. An item that is not selected is selected alone first; a selected item keeps the selection. Rows that do not apply are left out; rows that apply but cannot act now are drawn not available.

| Row | Shown when | Does |
|---|---|---|
| `Examine` | One item is selected | Opens its examine window |
| `Select All` | One item is selected, not worn and not protected, and the packs hold more of exactly its kind | Selects every item of that kind in every pack, leaving protected ones out (items already selected stay) |
| `Split Stack` | One item, a stack of 2 or more, not worn | Opens the split box |
| `Move to Pack` | Always | Submenu: the main pack, then each side pack by name, no foci. Moves the selected items to the end of that pack, never joining a stack; items already there stay. A worn item is taken off into that pack |
| `Sort Pack` | The right-clicked item is in a pack (not worn) | Submenu `Item Type`, `Weight`, `Value`; see [Sort Pack](sort_pack.md). Not available on a protected pack |
| `Protect Items` | A selected item, not worn, is not protected | Marks every selected item that is not worn |
| `Unprotect Items` | A selected item is marked by itself | Takes the mark off every selected item |

"Of exactly its kind" means the same item class; a bag of salvage matches other bags of the same material that are also full, or also partly filled.

## What it needs from the client

- The character's inventory: the main pack's and each side pack's items in slot order, with item class, stack size and maximum, item type, icon with its underlay, material and units for salvage; worn items with where they are worn and where each item can be worn.
- The server's answers: an item's new container or wielder, a stack's new size, an item gone, and the inventory refusal message.
- Messages: put item in container at a slot, merge stacks, split a stack to a slot, wield at a location, drop, give, and the game's own drag-and-drop on the world and on its windows.
- The game's selected object, its use and use-on-target, and its busy cursor.
- A 3D model of the character with its body parts, and a way to find the part under a point (for picking from the model).

## Options and saved state

- Open packs: per character, on the computer. The main pack is open the first time.
- The page's height: per computer.
- The selection, a drag, a series and the split box are never saved.

## Edge cases

- A drop that would do nothing shows no `slot_drop` and sends nothing.
- More items let go on a pack than it has room for: the ones that do not fit are skipped when their turn comes, and the chat line counts them.
- An item that leaves the inventory while a series runs is skipped at its turn.
- Escape, in order: ends a drag, else stops a series, else closes the split box, else clears the selection, before any window closes.
- The right-click menu does not open while a series runs or a question is open.

## Windows and pieces

- Window pages: [backpack](../../standards/windows/backpack.md), [main pack's window](../../standards/windows/main_pack_window.md), [menus](../../standards/windows/menus.md).
- Layout data: [backpack](../../layouts/windows/backpack/), [menus](../../layouts/windows/menus/).
- Pieces: `slot_selected`, `slot_drop`, `mark_protected`, `menu_frame`, `menu_arrow`, `targetbar_split`, `slider_track`, `slider_handle_ready`. Slot layers: [Slots](../08_slots.md).
