# Protected items and packs

Protection marks items and packs that the automatic features must leave alone: `Give All`, `Select All`, `Sort Pack`, `Autopack`, `Auto Combine`, `Recharge Equipment`, and a whole pack dropped somewhere. Everything the player does by hand to one item still works on a protected item. Protection lives only in the client: the server knows nothing of it. Player's view: [Protected items and packs](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#protected-items-and-packs).

## Rules

### What counts as protected

An item is protected when any of these holds:

1. it is worn or wielded (always, with no mark and no way to change it);
2. it carries its own mark, set by `Protect Items`;
3. it is in a pack whose `Protect Pack` is on (the main pack can be protected too).

### What protection blocks

| Feature | With a protected item |
|---|---|
| `Give All` | Skipped: only items that are not protected are counted and given |
| `Select All` | Skipped; a protected item's own menu has no `Select All` row. Items already selected by hand stay selected |
| `Sort Pack` | The item keeps its slot. A protected pack cannot be sorted: `Sort Pack` is not available ([Sort Pack](sort_pack.md)) |
| `Autopack` | The item stays where it is ([Autopack](autopack.md)) |
| `Auto Combine` | The stack or salvage bag is never joined or combined. A Ust in a protected pack still serves as the tool |
| `Recharge Equipment` | A protected mana stone is never used ([Auto Combine and Recharge Equipment](auto_combine_and_recharge.md)) |
| A side pack dropped on another pack's slot, or on the loot or chest window | Protected items stay in the pack; with `Protect Pack` on, nothing moves |
| A side pack dropped on the vendor, salvage, trade or house window | Protected items are left out; the others are added one at a time |

### What protection does not block

- Dragging a protected item anywhere by hand: to another slot or pack, to the vendor, trade, salvage or house window, to the ground, to a player.
- `Give Selected`: protected items in the selection are given ([Give Selected and Give All](give_selected_and_give_all.md)).
- `Move to Pack`, `Split Stack`, using the item, and using it from the Shortcut Menu or by [Recovery](recovery.md).
- Dropping a protected pack, or a pack holding protected items, on the ground.
- A Decal plugin, in this client: plugins do not know the protection, so one that salvages or moves items can act on protected items.

### Setting and clearing

| Goal | How |
|---|---|
| Protect items | Select them; right click one; `Protect Items`. Shown when a selected item, not worn, is not protected. Marks every selected item that is not worn |
| Unprotect items | Right click; `Unprotect Items`. Shown when a selected item carries its own mark. Takes the mark off every selected item |
| Protect a pack | Right click the pack in the packs column, or in the main pack's window's row; `Protect Pack` |
| Unprotect a pack | The same menu; `Unprotect Pack` |

- `Unprotect Items` clears only an item's own mark. An item in a protected pack stays protected until the pack is unprotected or the item leaves that pack.
- An item's own mark follows the item to any pack. Protection by a pack belongs to the pack: an item moved out of it is no longer protected by it.
- A focus has no `Protect Pack` row. The pack menu has neither row while a series of moves runs, and the item menu does not open then.

### The mark

- `Show Protected Items`, the last large gem of the Backpack page, switches the marks on and off. It changes only what is drawn, never what is protected.
- While it is on, `mark_protected` shows at the bottom left of the icon of every protected item in a pack (Backpack page and main pack's window), of every protected pack in the packs column and in the main pack's window's row, and of a Shortcut Menu slot that holds a protected item. Worn items never show it.
- The gem is lit while the marks show. Size and place of the mark: [Slots](../08_slots.md).

## What it needs from the client

- Each item's object id, the pack it is in, and whether it is worn; the character's packs.
- A local store per server and character. Nothing is sent to the server, so another client, or the same client on another computer, does not see the protection.

## Options and saved state

- Saved per server and character, on the player's computer: the marked items, the protected packs, and `Show Protected Items` (on the first time).
- Once the inventory has settled (8 seconds after entering the world), marks on items and packs the character no longer has are removed from the saved state. An item given, sold or dropped, and later taken back, comes back without its mark.

## Edge cases

- Selling a protected item by dragging it to the vendor works; only a whole pack dropped there leaves protected items out.
- A selection that mixes protected and unprotected items shows both `Protect Items` and `Unprotect Items` when some carry their own mark and some are not protected.
- With every item protected, `Give All` has nothing to give and asks nothing.
- `Select All` on an unprotected item leaves out the protected items of its kind.
- Worn items cannot be marked: `Protect Items` and `Unprotect Items` skip them, and a menu for worn items alone has neither row.

## Windows and pieces

- Window pages: [backpack](../../standards/windows/backpack.md), [main pack's window](../../standards/windows/main_pack_window.md), [menus](../../standards/windows/menus.md), [shortcut menu](../../standards/windows/shortcut_menu.md).
- Layout data: [backpack](../../layouts/windows/backpack/).
- Pieces: `mark_protected`; the gem `gem_on`, `gem_off` with `sym_show_protected_items_on`, `sym_show_protected_items_off`.
