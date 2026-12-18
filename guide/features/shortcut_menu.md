# Shortcut Menu

Slots the player fills with items, spells, attacks, macros and automatic functions, and uses by a click or a key. There are 12 slots in a row, 1 to 4 rows shown and 8 pages; all rows change with the page. Each slot stands for something the player wants at hand, not for one fixed object: an item slot uses any carried item of that kind. Player's view: [Shortcut Menu](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#shortcut-menu), [Slots](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#slots).

## Rules

### Pages, rows and places

- A character has 8 pages of 48 places: 4 rows of 12. Rows count from the bottom: the bottom row is row 1. `Shortcut Menu Rows` shows the lowest 1 to 4 rows; a row not shown keeps its slots, and their keys still work.
- The page arrows, `Next Page` and `Previous Page` change the page by one. After page 8 comes page 1, and before page 1 comes page 8. Every row changes with the page.
- While the [macro window](macros_and_functions.md) is open the page cannot change by any way; its arrows draw at half brightness.

### What a slot holds

| Slot | Put there by | A press |
|---|---|---|
| Item | Dropping an item from the Backpack, a pack window or an equipment slot | Uses a carried item of that kind (below) |
| Target Self | Dropping the main pack on a slot, or the function | Completes a pending item use on the character; otherwise selects the character |
| Spell | Dropping a known spell from the Spellbook, or a double click there | Casts the spell at the selection, as the client's own cast does |
| `Melee High` to `Missile Low` | The macro window's function | One attack at that height, at the attack power already set (not charged by holding) |
| `Wand Spell` | The function | Casts the held caster's own spell through the caster (see [Macros and functions](macros_and_functions.md)) |
| Macro | The macro window | Runs its chat commands ([Macros and functions](macros_and_functions.md)) |
| Element changer | `Element Changer`, seven at once | [Element Changer](element_changer.md) |
| `Auto Buff` | The function | [Auto Buff](auto_buff.md) |
| `Health Recovery`, `Stamina Recovery`, `Mana Recovery` | The function | [Recovery](recovery.md) |
| `Summon` | The function | [Summon](summon.md) |

### Item slots

- **The kind:** an item matches a slot when its class id is the slot's (the icon, for an item with no class id), its item type is the slot's, and its name is the slot's, case ignored.
- **Which carried item a press takes:** spent items are passed over (a healing kit, or any item with a count of uses, at 0 uses). Of the rest, the item first put in the slot when it is still carried, else the one with the lowest object id.
- **A kit** (an item with the healer flag) is used on the selected player when that player is alive, is not the character, and the server would allow it (the same player-killer status, or a target with none); otherwise on the character. With no target: `No valid healing target.`
- **While an item use waits for its target** (the cursor is using an item), a press on an item slot makes that slot's item the target. Nothing else happens.
- **Any other item** is used as a double click in the inventory would: a worn item goes back to the main pack, a weapon or armor is wielded, anything else is used. Missile weapons also take their ammunition: [Missile weapons and ammunition](missile_weapons_and_ammunition.md).

### When a slot can act

A slot that cannot act now is drawn darkened, and its tooltip gives the reason. A press on it shows the reason as a notice and does nothing. The mode checked is the one the server last confirmed. The checks, in this order:

| Slot | Reason, when it fails |
|---|---|
| Any, outside the world | (no reason, no action) |
| Target Self, macro, element changer, recovery | Always available |
| `Summon` with no essence | `None available in your inventory.` Otherwise as an item slot of its default essence |
| `Wand Spell` | `No magic caster is held.`, `The held caster has no spell.`, `Requires magic stance.` |
| Item | `None available in your inventory.`, `This item cannot be used.` |
| `Auto Buff` | `Waiting for the current action.` while a mode change is pending, `Requires magic stance.` in a mode it cannot start from, `No Casting Item Available` |
| Spell | `This spell is not known.`, then the mode: `Requires magic stance.` |
| Melee or missile attack | `Requires melee stance.`, `Requires missile stance.` |
| All of the above, then | `Cannot act while dead.`, `Waiting for the current action.` (a use is under way or an equipment swap is pending) |

A spell cast the client cannot send shows `Select a valid target for this spell.`

### Using a slot

- A click on the slot, or its key. An empty slot does nothing.
- Keys act on the page shown, in any row, shown or not. They act only while the menu is shown, and wait while a text field of AC++ has the keyboard.
- While an `Auto Buff` run is under way no other press is taken, except a recovery slot and the running slot itself. A press on the slot of a running macro or `Auto Buff` run stops it at the press, before the release, and does not start it again.

### Filling, moving and clearing

- **Drop an item** on a slot: it must be in the character's packs or worn by the character; it stays where it is and nothing is sent. Otherwise: `Drag an item from your own inventory.` **Drop a spell** from the Spellbook: known spells only.
- **Double click a spell** in the Spellbook: it goes to the first empty slot of the page shown, among the rows shown, the bottom row first, left to right. With none: `No empty slots available.` This works while the menu is closed too.
- **Drag a slot onto another** of the same page: the two swap; a filled slot onto an empty one moves. Keys stay with their places, not with the slots.
- **Drag a slot out** of the menu, onto no slot of it: the slot is cleared. Onto the Auxiliary Menu: nothing.
- `Disable Dragging` on: no drag starts from a slot. Drops onto slots and `Clear Slot` still work.
- A slot put in a place by a drop, a double click or a new function never comes with `Autocast` on. A slot moved by a swap keeps it.
- `Clear Page` asks `Clear All Shortcut Slots?` with `Clear Page` and `Cancel`, then clears all 48 slots of the page that was shown when it asked, if that page is still shown. It is not available on an empty page.

### Slot menu (right click)

| Slot | Rows, in order |
|---|---|
| Empty, item, spell, element changer | `Examine` (a spell, or an item that is carried), `Set Key...`, `Add Macro...`, `Clear Slot` |
| Macro | `Set Key...`, `Edit Macro...`, `Clear Slot` |
| Attack, Target Self, `Wand Spell` | `Examine` (a wand slot with a spell), `Edit Macro...`, `Set Key...`, `Clear Slot` |
| `Auto Buff` | `Edit Macro...`, `Set Key...`, `Clear Slot`, `Autocast`, `Buff While Idle` |
| `Summon` | `Edit Macro...`, `Set Key...`, `Clear Slot`, `Autocast` |
| Recovery | `Edit Macro...`, `Autocast`, `Set Key...`, `Clear Slot` |

- `Examine` opens the spell's examine window, or selects and appraises the carried item a press would take. `Set Key...` opens Settings on `Keybinds` with the slot's command selected and its first key cell waiting for a key.
- `Autocast` and `Buff While Idle` switch on and off and show a check mark while on. `Autocast` is not available while another slot of the same function, on any page, has it on: one `Auto Buff`, one `Summon` and one of each recovery function per character. `Buff While Idle` is available only while `Autocast` is on, and goes off with it.

### Slot marks

| Mark | Rule |
|---|---|
| Count, bottom right | An item that stacks: the total of every matching carried stack that is not spent; 0 in the muted text color when none is carried. An item that does not stack shows none: a weapon, armor, clothing, jewelry or a caster, unless its largest stack is known to be more than 1 |
| Uses left, in place of the count | An item with a count of uses (a kit, an essence; a `Summon` slot's default essence): the uses of the item a press would take. White from 5, #D9A520 at 2 to 4, #BC1C03 at 1 and 0 |
| Cooldown cover | `Cooldown Timers` on, an item or `Summon` slot whose item's shared cooldown runs: #282828 at 72% over the slot, with the whole seconds left, rounded up. The press is not blocked |
| Target effect timer | `Show Target Effect Timers` on, spell slots: while this spell of the character's is on the selected creature, a shade of #617C95 at 55% over the lower part of the slot, as high as the share of its time left, with the seconds (m:ss from 60) |
| Red shade | #D73228 at 45%: an attack slot out of range ([Out-of-range shading](out_of_range_shading.md)); for 0.2 seconds after a key stopped a macro; while the left button is held on a running slot |
| Running | A running macro's or `Auto Buff` run's slot, while its page is shown: #3CC850 over the slot, its opacity easing from 10% to 30% and back once every 2 seconds |
| Orange ring | The element changer of the element every war spell on the page has: #FF9A2E, 2 px, inside the slot's line |
| `mark_autocast` | `Autocast` on: top left. `mark_autocast_paused` in its place for `Summon` in peace mode and for `Auto Buff` while no run could start |
| `mark_spirit`, `mark_buff_idle` | Bottom left: `Summon` with `Autofill Spirit`; `Auto Buff` with `Buff While Idle` |
| `mark_protected` | An item slot whose item is protected ([Protected items and packs](protected_items.md)) |

The tooltip shows the slot's name, `Key: ` and the key (or `No key`), the reason it cannot act, and for a macro its number of lines. An empty slot's tooltip says `Drag an item or a spell here.`

### The menu itself

- `Smaller` and `Larger` scale the menu alone, 80% to 200% in steps of 10, on top of `Interface Scale`. The bottom left corner stays put. At a limit the button is not available.
- `Pin` hides the head, the frame and the ground; holding Left Control shows them again. With `Hide Blank Slots` on and the menu pinned, empty slots draw nothing and take no press, except while something is dragged or Left Control is held.
- `Close` hides the menu. A running macro or `Auto Buff` run stops, slot and page keys do nothing, and nothing automatic runs (no `Autocast`, no ammunition, no recovery). The target window's Shortcut Menu gem or `Toggle Shortcut Menu` (no default key) shows it again with its place, pin, scale and page; the key does nothing while [Hide UI](hide_ui.md) hides the interface.
- While shown, the menu reads the character's state every 0.15 seconds for its marks and automatic functions.

### Keys

- **Defaults:** row 1 takes 1 2 3 4 5 6 7 8 9 0 - = from left to right; row 2 the same keys with C held, row 3 with V held, row 4 with Alt. Their labels read 1, C+1, V+1 and A+1.
- C and V are held keys: held like a modifier while the number key is pressed. The label writes modifiers as `C+` (Ctrl), `S+`, `A+`, then held keys the same way, so held C and Ctrl both read `C+`.
- `Next Page` and `Previous Page`: the mouse's forward and back thumb buttons. Each place is a command of its own, named by row and slot (Row 2, Slot 1), in the `Shortcut Menu` group of `Keybinds`. See [Settings and keys](settings_and_keys.md).

## What it needs from the client

- The carried items with their class id, name, icon, underlay, overlay, item type, stack size and largest stack, uses left and full uses, the healer flag, shared cooldown id, and where each is (pack or worn).
- The known spells with each spell's name and icon from the game's data; the combat mode the server confirmed; whether a use or an equipment swap is under way; whether the character is dead.
- The running cooldowns: the server sends each as an enchantment whose spell id is the cooldown id plus 32,768, with its duration.
- The selected object. For the target effect timer, a record of the character's own spells that landed on each creature, from the server's chat line that confirms each cast, timed by the spell's base duration. This client keeps that record in its Lua plugin system; another client keeps its own from the same chat lines.
- The client's chat command path (for macros), its key bindings with held keys, and the Settings `Keybinds` page.

## Options and saved state

| Option (Settings, Game Play, `Shortcut Menu Options`) | Default | Range |
|---|---|---|
| `Shortcut Menu Rows` | 3 | 1 to 4 |
| `Shortcut Menu Opacity` | 75% | 20% to 100%; the ground of this menu and the Auxiliary Menu |
| `Show Auxiliary Shortcut Menu` | On | |
| `Show Target Effect Timers` | On | |
| `Show Key Labels` | On | |
| `Hide Blank Slots` | Off | |
| `Disable Dragging` | Off | |
| `Cooldown Timers` | On | |
| `Shortcut Range Indicator` | On | |

- The options are kept per computer. Per server and character: the 8 pages with every slot and its own settings, the page shown, and the record of the spells `Auto Buff` cast on armor. Written after every change. A new character starts with empty pages.
- Per character: the menu's place, pin, own scale and whether it is closed. The own scale never changes `Interface Scale`.

## Edge cases

- **Item not carried:** the slot keeps its saved look and stays filled; it is drawn darkened with `None available in your inventory.` and a count of 0.
- **Fewer rows:** slots of rows no longer shown are kept and keep their keys; an `Autocast` on one of them keeps working. `Autocast` works on every page, shown or not.
- **Two `Autocast` slots of one kind in saved data:** the first in page order keeps it. **Saved data that cannot be read:** the pages start empty; the old data is kept as a copy before anything is written over it.
- **Character or server change:** the other character's pages are read; a running macro stops. **AC++ turned off:** a running macro and `Auto Buff` run stop and the macro window closes.

## Windows and pieces

- Window: [Shortcut Menu](../../standards/windows/shortcut_menu.md), layout data in [layouts/windows/shortcut_menu/](../../layouts/windows/shortcut_menu/); default places in [layouts/defaults/](../../layouts/defaults/).
- Related windows: [Macro window](../../standards/windows/macro_window.md), [Auxiliary Menu](../../standards/windows/auxiliary_menu.md), [Target window](../../standards/windows/target_window.md) (the gem), [Settings](../../standards/windows/settings.md). Slot layers and dragging: [Slots](../08_slots.md).
- Pieces: `slot_empty_ready`, `slot_filled_ready` and their hover and held looks, `slot_drop`, `attack_melee`, `attack_missile`, `mark_autocast`, `mark_autocast_paused`, `mark_spirit`, `mark_buff_idle`, `mark_protected`, `winbtn_clear`, `winbtn_pin`, `winbtn_pin_on`, `winbtn_close`, `page_arrow_up`, `page_arrow_down`, `page_arrow_left`, `page_arrow_right`, `tooltip`.
