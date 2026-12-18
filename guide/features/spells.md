# Spells page

The `Spells` section of the [main menu window](main_menu_window.md) has two pages. `Spellbook` lists the character's spells with filters and a description of the selected spell, and puts spells on the Shortcut Menu. `Components` shows the spell components carried, sets how many of each to keep, and can buy the shortfall when a vendor opens. Player's view: [Spells](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#spells).

## Rules

### The spell list

1. The list holds every spell the character knows, in the game's spellbook order: the spell table's display order, then the spell number. There are no tabs and no favorites: one list, narrowed by the filters.
2. Each row shows the spell's icon and name. Nothing on this page casts a spell; spells are cast from the [Shortcut Menu](shortcut_menu.md).
3. A spell shows when all of these hold:

| Filter | A spell passes when |
|---|---|
| `Schools` (`Creature`, `Item`, `Life`, `War`, `Void`) | its school is checked, or it has no school |
| `Levels` (1 to 8) | its level is checked, or it has no level |
| `Self`, `Other` | neither box is checked, or the spell is in a checked group |
| `Harmful`, `Beneficial` | neither box is checked, or the spell is in a checked group |

4. With no school and no level checked at all, the list is empty.
5. Groups come from the spell table:
   - **Self:** the spell has the self-targeted flag.
   - **Other:** no self-targeted flag, and the spell needs a target. A beneficial Item spell whose target can only be a weapon, armor, clothing or a caster (a bane, for example) is in both `Self` and `Other`, since it is cast on the character's own gear.
   - **Beneficial:** the spell has the beneficial flag.
   - **Harmful:** no beneficial flag, and the spell has a duration (an enchantment).
   - An untargeted spell (a ring, a recall) is in neither `Self` nor `Other`; a war projectile or a portal spell is in neither `Harmful` nor `Beneficial`.
6. Inside each pair the checked boxes add up; the pairs, the schools and the levels narrow each other.

### Selection and the description

- A click selects a spell and shows it in `Spell Description`. The selection is kept per window. When the page opens, or when the selected spell is filtered out, the first spell in the list is shown.
- The description shows the spell's icon and name, then `School`, `Difficulty`, `Base Mana`, `Range` and `Base Duration`, the description, and the ingredients. `Range` reads Self for a spell cast on oneself. A value the game data does not give shows an en dash.

### Putting a spell on the Shortcut Menu

- A double click, or `Add to Shortcut Menu` in the spell's menu, puts the spell in the first empty slot of the Shortcut Menu page shown: the bottom row first, from the left, then each row above it, counting only the rows the menu shows. With no empty slot, the notice `No empty slots available.` shows and nothing changes.
- Dragging a spell onto a Shortcut Menu slot puts it there. Let go anywhere else on an AC++ window, nothing happens.

### The spell's menu

Right click a spell: `Examine`, `Add to Shortcut Menu`, `Remove from Spellbook`.

| Row | Does |
|---|---|
| `Examine` | Opens the spell's examine window |
| `Add to Shortcut Menu` | As a double click |
| `Remove from Spellbook` | Asks "Remove <spell> from the Spellbook?" (title `Remove Spell`, buttons `Cancel` and `Remove`), then sends the server's remove-spell request |

### A spell learned

When the server reports a newly learned spell whose school and level are checked, the client shows it: a window already on `Spellbook` comes to the front; else an open window on the `Spells` section changes to `Spellbook`; else `Spellbook` opens as its key would. The spell is selected and scrolled into view. A spell the school or level filters hide opens nothing, and learning never changes the filters.

### Components

1. Eleven rows, always in this order: `Lead Scarab`, Iron, Copper, Silver, Gold, Pyreal and Platinum Scarab, Diamond Scarab, `Mana Scarab`, `Prismatic Taper`, `Chorizite`. A component the game data does not have is left out.
2. `Held` is the number carried in every pack: each item of that kind counts its stack size, at least 1.
3. `Keep` is the server's desired amount for that component. The field takes digits only, from 0 to 5,000 (`Prismatic Taper`: 0 to 40,000). Enter, or leaving the field, sends the amount when it changed. Escape sends nothing.
4. `Automatically Buy Spell Components` is a switch, off at first. Its name shows as a tooltip when the pointer has rested on it for 0.5 seconds.
5. While it is on, each time a vendor window opens the client compares every row whose `Keep` is above `Held` with the vendor's stock. When the vendor sells at least one such component, it asks `Buy Spell Components?` (`Yes`, `No`).
6. `Yes` works out the shortfalls again as they are at that moment, then buys each `Keep` minus `Held` as one series of purchases, each no larger than the vendor's purchase limit for that item. The progress reads "Buying Items: <n> of <total>", counted in purchases.
7. `No` buys nothing. The client asks again only when a vendor window is opened again.
8. Turning the switch on while a vendor window is open does not ask for that window; the next vendor opened does.

## What it needs from the client

- The character's known spells, and the spell table from the game files: name, icon, school, level, display order, flags (self-targeted, beneficial), target type, duration, description, power, mana, range and components.
- The spellbook filters the server keeps for the character (schools and levels), and the message that sets them.
- The server's spell-learned event and remove-spell request.
- The Shortcut Menu's slots and the page it shows ([Shortcut Menu](shortcut_menu.md)), and the examine window for a spell ([Vendor, trade, salvage, loot and examine](vendor_trade_loot.md)).
- The component table from the game files, the items in every pack with their kind and stack size, the server's desired component amounts and the message that sets one.
- The open vendor's stock with prices and purchase limits, the buy message, and the character's money.

## Options and saved state

- `Schools` and `Levels`: kept by the server for the character; a click sends the new filters at once.
- `Self`, `Other`, `Harmful`, `Beneficial`: off at first; kept per character on the computer.
- `Keep` amounts: kept by the server.
- `Automatically Buy Spell Components`: off at first; kept per character on the computer.
- The selected spell: per window, while the window is open.

## Edge cases

- Learning a spell while every `Spells` window is closed opens one.
- Filtering out the selected spell moves the selection to the first spell shown; with nothing shown, the description is empty.
- A purchase the client cannot afford, or one above the vendor's limit, is skipped and the series goes on; at the end one chat line says how many of how many were bought.
- Escape stops a purchase series after the purchase in progress.
- Closing the vendor before answering `Yes` buys nothing.

## Windows and pieces

- Window page: [spells](../../standards/windows/spells.md); the window: [main menu window](../../standards/windows/main_menu_window.md); the spell menu: [menus](../../standards/windows/menus.md).
- Layout data: [spells](../../layouts/windows/spells/).
- Pieces special to the page: `check_on`, `check_off`, `toggle_on`, `toggle_off`, `input`, `menu_frame`.
