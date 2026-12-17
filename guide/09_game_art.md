# 9. Game art a client must supply

ACUI ships none of this. Every row is read from the user's own game files (`portal.dat`, `client_cell_1.dat`, `client_local_English.dat`) by the client.

## Icons

| What | Where it shows | Notes |
|---|---|---|
| Item icon with its underlay, overlay and effect | Backpack page, pack windows, loot, vendor, trade, salvage, Shortcut and Auxiliary Menus, macro window, hover card, Find Target, Global Inventory, quests | 32 by 32, composited in layers |
| Spell icon with its school and level frame | Spellbook, Shortcut Menu, effects, examine, hover card | 32 by 32 |
| Spell component icon and its ground | Spells, Components | Two layers |
| Attribute, vital and skill icons | Character pages | |
| Empty equipment slot pictures, empty pack picture | Backpack page, main pack's window, loot | One per equipment place |
| The container ground under the main pack's icon | Backpack page | The icon itself is in `assets/game/` |
| Wand icon, summoning essence ground | Shortcut Menu, macro window | |
| The bag shown on the target window while dragging | Target window | |

## Whole windows of game art

| What | Where it shows |
|---|---|
| Chess pieces and the selection frame | Chess |
| Barber controls: row arrows, turn buttons, dial, color spots | Barber |
| The character model | Backpack page (paper doll), examine on a player or creature, barber preview |

## Cursors

The busy cursor, the use-with cursor and the other action cursors are the game's own. The interface only picks which one shows.

## Maps

| What | From |
|---|---|
| The far terrain picture of the world | Baked from the terrain in the cell file |
| Close-up terrain tiles | The cell file |
| Dungeon outlines | The cell file's room shapes |
| Impassable terrain and contour lines | Worked out from the terrain heights |

Dots on the map and Compass are drawn shapes, colored by object type; they are not game pictures.

## Text

- Object, item and spell names and descriptions come from the game files and the server.
- The chat rows can use the game's own fonts.
- Location names for the Atlas are not in ACUI; a client brings its own list.

## The pictures ACUI does include

`assets/game/` has the target window's ground with its stance pictures, the use and examine buttons, the attack slot pictures, the spirit mark and the main pack's icon. A client that prefers to read these from the game files too can; `assets/game/README.md` lists them.
