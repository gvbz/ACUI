# Auxiliary Menu

The game's own item shortcut slots 1 to 16, shown as two rows of eight. They hold items only, are kept by the server with the character, and do not change with the Shortcut Menu's page. The menu is a view of what the server already stores, so it works the same on every server that keeps the retail shortcut list. Player's view: [Auxiliary Menu](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#auxiliary-menu).

## Rules

### The slots

- The server keeps 18 item shortcuts per character; the menu shows the first 16: slots 1 to 8 in the top row, 9 to 16 in the bottom row. Slots 17 and 18 are kept but not shown.
- The server sends the list when the character enters the world, with the character's description: for each filled slot its index (from 0) and the item's object id.
- The client keeps an item in at most one slot.

### Using a slot

- A click on the slot, or its key: if the slot's item is carried by the character, it is used as a double click in the inventory would: a worn item goes back to the main pack, a weapon or armor is wielded, anything else is used. An item that is not carried, or an empty slot, does nothing.
- While an item use waits for its target, the slot's item becomes that target.
- The keys are the client's commands `Shortcut 1` to `Shortcut 16` (and `Shortcut 17`, `Shortcut 18`, with no key). They work whether or not the menu is shown.

| Slots | Default keys | Labels |
|---|---|---|
| 1 to 8 | F1 to F8 | F1 to F8 |
| 9 to 16 | F1 to F8 with C held | C+F1 to C+F8 |

### Filling and moving

What the client sends, step by step, when an item is dropped on slot n:

1. The item must be one the character carries in its packs; worn items and the main pack are refused. Otherwise: `Drag an item from your own inventory.`, or from the game's own check `You cannot make a shortcut to the ` and the item's name.
2. The item already in slot n is the displaced item. If it is the dropped item, nothing happens.
3. If slot n holds an item: a remove message for slot n.
4. Every other slot that holds the dropped item: a remove message for it.
5. The add message: slot n, the item's id.
6. The displaced item, if any: dragged from another slot of this menu, it goes to the slot the drag came from (the two swap). Dropped from a pack, it goes to the first empty slot after n, counting on through all 18 and around; with none empty it is no longer in any slot.

- **Drag a slot out** of the menu, onto no slot: the remove message for it.
- **Drag onto the Shortcut Menu,** or a Shortcut Menu slot onto this menu: nothing. Spells are never taken.
- **Wire format:** add shortcut is the game action 0x019C with the index (32 bits), the object id (32 bits) and two 16-bit zeros (an unused spell); remove shortcut is 0x019D with the index. Both go on the game's weenie queue.
- After login, once an item's description arrives, a slot that holds a player, a creature, a fixed object or an item of an open vendor is removed.

### Slot menu (right click)

- `Examine` (when the slot holds an item), `Set Key...`, `Clear Slot`.
- `Examine` selects and appraises the item. `Set Key...` opens Settings on `Keybinds` at the slot's command. `Clear Slot` sends the remove message.

### Look

- Each slot shows the item's icon with its underlay and overlay, its stack size when over 1 (that one stack, not a total), its key label, and `mark_protected` for a protected item. There are no uses, cooldowns, marks for functions, or not-available looks.
- The tooltip: the item's name, `Key: ` and the key (or `No key`); an empty slot says `Drag an item here.`

## What it needs from the client

- The shortcut list from the character's description at login, and the two game actions above. Any server that keeps the retail shortcut list supports it; there is no server command or extension.
- Each item's object description (icon, overlay, underlay, stack size, container and wielder), to draw it and to tell whether it is carried.
- The client's item use (the inventory double click) and its pending use-with-target state.
- Retail's own shortcut bar did the same with these slots; a client that already has that bar only needs the new look.

## Options and saved state

| Option | Default | Effect |
|---|---|---|
| `Show Auxiliary Shortcut Menu` (Settings, Game Play, `Shortcut Menu Options`) | On | Shows or hides the menu |
| `Shortcut Menu Opacity` | 75% | Its ground's opacity, the same as the Shortcut Menu's |

- The slots are saved by the server, not the client. A character sees the same slots on every computer.
- The menu's place is kept per character. It has no pin, no close button and no scale of its own: it follows `Interface Scale`.

## Edge cases

- **Item dropped, given away or sold:** the server's list may still hold it; the slot shows it only while the client knows the object, and a press does nothing unless it is carried.
- **All 18 slots full and an item dropped on a filled slot:** the displaced item loses its slot.
- **An item dropped that is already in another slot:** it leaves that slot.
- **The menu hidden:** its keys still use the slots.

## Windows and pieces

- Window: [Auxiliary Menu](../../standards/windows/auxiliary_menu.md), layout data in [layouts/windows/auxiliary_menu/](../../layouts/windows/auxiliary_menu/); default places in [layouts/defaults/](../../layouts/defaults/).
- The Shortcut Menu beside it: [Shortcut Menu](shortcut_menu.md).
- Pieces: `slot_empty_ready`, `slot_filled_ready` and their hover and held looks, `mark_protected`, `tooltip`.
