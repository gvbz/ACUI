# Packs

The packs column of the `Backpack` page lists the main pack and every side pack and focus. Several packs can be open at once, each under its own heading, and a pack can be dropped somewhere to move what it holds. The main pack's window is a compact window for one pack at a time. Packs can be renamed; the names stay on the player's computer. Player's view: [Packs](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#packs), [Main pack's window](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#main-packs-window).

## Rules

### The packs column

1. The main pack is first, then the side packs and foci in the order the server keeps them.
2. The column has one place for each side pack the character can carry: the character's container capacity (7 when the server sends none), at least the number of side packs carried, from 1 to 24. The column shows at most 13 places, the main pack's included. A place with no pack shows the game's empty-pack symbol and has no tooltip.
3. Tooltips: the main pack shows `Main Pack`, or its given name once renamed. A side pack shows "<name> (<items>/<slots> items)". A focus shows its name alone.
4. A focus is an object in a pack place that is not a container: it holds nothing, has no block, and takes no items.
5. A click on a pack opens or closes its block on the page; an open pack shows `slot_selected`. Open packs are kept per character; the first time only the main pack is open. A side pack used in the game (opened from the world or the game's own controls) opens its block and scrolls it into view.
6. A pack that leaves the inventory leaves the open list once the inventory has settled, 8 seconds after entering the world.

### Dropping on a pack, and dropping a pack

- An item let go on a pack in the column, on a pack of the main pack's window's row, or on a pack block's ground goes into that pack at its end.
- A side pack or focus dragged within the column:

| Let go on | Result |
|---|---|
| Another place of the column | It moves to that place; the packs between shift by one |
| Its own place | Nothing |
| An empty place | It goes last |
| The main pack's place | Nothing: the main pack never moves and takes no place change |
| A slot of another pack | Its items that are not protected move there in their order, from that slot on, as many as that pack has free slots, never joining a stack. With `Protect Pack` on, nothing moves |
| The loot or chest window | Its items that are not protected move into that container, one at a time |
| The vendor or salvage window | The whole pack is added by the game's own rule, when it holds no protected item; else its other items one at a time |
| The trade or house window | Its items that are not protected, one at a time |
| The ground | The pack itself is dropped with everything in it |
| A creature or another object in the world | Nothing |

- An empty side pack let go on another pack's slot or on the loot window moves itself into that container when the container takes packs; when it does not, the chat line `That container cannot accept this pack.` shows. Let go on the main pack, where it already is, it does nothing.
- Dropping a pack on the ground asks "Drop <pack name> and Its Contents?" (`Yes`, `No`) when the pack holds anything or its contents are not known yet; an empty pack drops at once. This is a drop by hand: protection does not matter. A focus is sent too; when the server refuses (an attuned pack or item), its own message shows and nothing else.
- A focus can only move within the column or to the ground.

### The pack menu

A right click on a pack in the column or in the main pack's window's row:

| Row | Shown when |
|---|---|
| `Examine` | Not the main pack |
| `Protect Pack` or `Unprotect Pack` | Not a focus, and no series of moves runs. See [Protected items and packs](protected_items.md) |

A focus has `Examine` alone.

### Rename Pack

1. A right click on a pack's name, on its heading on the Backpack page or at the top of the main pack's window, opens a menu with one row, `Rename Pack`.
2. The name becomes a text field holding the name, all selected.
3. At most 24 characters: typing beyond that is cut.
4. Enter keeps the new name, trimmed of spaces at both ends. An empty name brings back the default name (the game's). Escape, or a click anywhere else, ends the rename and keeps the old name.
5. Any pack can be renamed, the main pack too. One rename at a time: starting another ends the first.
6. The name shows on the pack's heading, in its tooltip, in `Move to Pack`, and at the top of the main pack's window.
7. Names are kept on the player's computer, per server and character, and never sent to the server. The name of a pack the character no longer carries is forgotten once the inventory has settled.

### The main pack's window

1. The pack picture at the right of the target window (tooltip `Main Pack Window`) opens and closes it. Only the main pack has this window.
2. Left open at logout, it opens again at the next login, once the main pack is known. Closed by the player, it stays closed.
3. Escape never closes it. It has `Close` and no `Pin`.
4. It is sized by its top edge only, in whole rows of slots, from 13 (its first size) down to 3. The bottom edge and the width never move, so it stays lined up with the target window. Its place and rows are kept per character.
5. The row at the top holds the side packs in the column's order, 8 places; a place with no pack shows the empty-pack symbol.
6. A click on a side pack in the row shows that pack's slots in place of the main pack's and marks the pack with `slot_selected`. A second click on it shows the main pack again; a click on another pack shows that one. A focus shows nothing.
7. The name at the top is the shown pack's name. `Rename Pack` there renames the shown pack; showing another pack ends a rename.
8. When the shown pack has more slots than the rows hold at 8 across, the eighth column gives way to a scrollbar and the slots flow into 7 columns. The wheel scrolls by one row.
9. Its slots act as on the Backpack page ([Inventory](inventory.md)): one selection for both, the item menu with `Sort Pack`, dragging and the marks. A Shift range runs along this window's slots only.

## What it needs from the client

- The side packs and foci in the character's pack list, in the server's order, with their icons, slot counts and contents; the character's container capacity.
- Whether a side pack's contents are known (the server sends each pack's contents at login).
- Messages: move a pack to a place in the character's pack list, put an item in a container at a slot, drop an item, and the game's own add of a pack to the vendor's sell list and the salvage list.
- The server's refusal messages for a drop or a move.
- The target window's pack picture, which opens the main pack's window.

## Options and saved state

- Per character, on the computer: the open packs, the pack names, whether the main pack's window is open, and its place and rows.
- `Pack Window Opacity` sets the main pack's window's ground (see [the window page](../../standards/windows/main_pack_window.md)).

## Edge cases

- Moving a pack's items into a pack with fewer free slots: the first ones that fit move, the rest stay.
- A protected item in a pack dragged onto another pack stays where it is.
- A series of moves already running: dragging a pack starts nothing.
- A pack shown in the main pack's window that leaves the inventory: the window shows the main pack again.
- With no Backpack page open, opening the main pack's window reads the inventory first.

## Windows and pieces

- Window pages: [backpack](../../standards/windows/backpack.md), [main pack's window](../../standards/windows/main_pack_window.md), [menus](../../standards/windows/menus.md).
- Layout data: [backpack](../../layouts/windows/backpack/), [main_pack_window](../../layouts/windows/main_pack_window/).
- Pieces: `slot_selected`, `slot_drop`, `mark_protected`, `winbtn_close`, `scroll_chain_track_tile`, `input`, `menu_frame`.
