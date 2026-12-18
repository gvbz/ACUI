# Sort Pack

`Sort Pack` puts the items of one pack in order by `Item Type`, `Weight` or `Value`. It works out the new order once, then sends the fewest moves that reach it, one at a time, through the same series that moves dragged items. Protected items keep their slots and packs never move. Player's view: [Sort](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#sort).

## Rules

### Starting a sort

1. Right click any item in a pack, on the Backpack page or in the main pack's window. The item menu has `Sort Pack` when that item is in the main pack or a side pack (not a worn item). It is there also with several items selected.
2. `Sort Pack` opens a submenu: `Item Type`, `Weight`, `Value`. A row sorts the pack that holds the right-clicked item at once. Other packs are untouched. Nothing is remembered: there is no default type and no check mark.
3. On a protected pack, `Sort Pack` is drawn not available and has no submenu.
4. A sort does not start when a series of moves runs, when the pack is protected, when fewer than 2 of its items may move, or when the pack is already in order (no move needed).

### Which items may move

- An item that is protected (by its own mark or by a protected pack) keeps its slot. Worn items are not in a pack and are never part of a sort.
- An item the client has no description of yet keeps its slot.
- Side packs and foci are not items of the main pack's list for the sort: packs never move.
- Stacks are never merged and never split.

### The order

Each type is a list of keys, compared in order; the first key that differs decides. Items equal on every key keep the order they had (a stable sort).

| Type | Keys, in order |
|---|---|
| `Item Type` | class rank, low first; where it can be worn, low first; what it covers, low first; material, low first; name; stack size, largest first |
| `Weight` | burden of the whole stack, heaviest first; name |
| `Value` | value of the whole stack, most valuable first; name |

- **Class rank** comes from the item's class, worked out from its item type and description flags as Decal's object class does. The ranks, first to last: melee weapon, missile weapon, wand, staff or orb, armor, clothing, jewelry, gem, mana stone, healing kit, food, spell component, scroll, key, lockpick, money, trade note, salvage, Ust, base cooking, base alchemy, base fletching, crafted cooking, crafted alchemy, crafted fletching, plant, bundle, book, journal, sign, focus, container, services, housing, misc, unknown. Any other class comes after all of these, by its class number.
- A plain book (a writable item with the book description flag, no spell, that the class rule leaves unknown) counts as book.
- **Where it can be worn** is the item's valid equipment locations as a number (0 for an item that is not gear). **What it covers** is its clothing coverage as an unsigned number (0 for none).
- **Name** compares without case, and a run of digits by its value: Arrow 2 before Arrow 10; leading zeros do not count.
- **Burden** and **value** are the server's figures for the whole stack.

### Planning the moves

1. The target order: every item that keeps its slot stays in that slot; the other items, sorted, fill the remaining slots in order.
2. The longest run of items already in the right order among themselves stays where it is. Every fixed item is part of that run.
3. Every other item moves once, in the target's order: it is taken out of the list and put back just after the item that comes before it in the target order (the first item goes to slot 0). An item already in place sends nothing.
4. This matches a server that takes an item out of the pack's list and inserts it at the slot given, so the other items close the gap and open a new one. A fixed item can sit one slot off while the series runs; it is back in its slot at the end.

### Sending

- Each move is a put-in-container request for that pack at the planned slot, never a merge.
- The moves run as one series, one at a time: each is sent after the server answered the one before (the item is in the pack and no transfer is pending), or after 4 seconds with no answer.
- A move that cannot go at its turn (the item is gone) is skipped; the series goes on.
- During the series the busy cursor and "Moving Items: <n> of <total>" show at the pointer (series of more than one move).
- Escape stops the sort after the move in progress. The pack is left part sorted.
- When fewer moves went than were planned (skipped or stopped), one chat line says "<n> of <total> items moved."

## What it needs from the client

- Each item's create data: item type, description flags, valid equipment locations, clothing coverage, material, name, stack size, burden, value, and whether it has a spell. No appraisal is needed.
- The order of the items in each pack, and the server's answer to a move (the item's container and the end of the transfer).
- The put-in-container message with a slot.
- An object class like Decal's for the class rank. A client without one computes it from the item type and description flags.

## Options and saved state

None. The type is picked each time from the menu.

## Edge cases

- Items that arrive in the pack during a sort are not part of it; they stay where the server puts them.
- An item removed during a sort is skipped at its turn; the moves after it still go to their planned slots, so the pack can end part sorted. A second sort finishes it.
- A pack whose items are all protected, or with only one movable item, never sorts.
- The plan is made once, at the click; nothing is planned again while the series runs.
- While a sort runs, the item menu does not open, so no second sort can start.

## Windows and pieces

- The item menu and its submenu: [menus](../../standards/windows/menus.md), [Inventory](inventory.md#item-menu).
- Window pages: [backpack](../../standards/windows/backpack.md), [main pack's window](../../standards/windows/main_pack_window.md). Layout data: [menus](../../layouts/windows/menus/).
- Pieces: `menu_frame`, `menu_arrow`, `mark_protected`.
