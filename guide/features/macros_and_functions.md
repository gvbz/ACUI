# Macros and functions

A Shortcut Menu slot can hold a macro, a list of chat commands run in order, or a function: an attack, a target, a wand cast, element changers, or one of the automatic functions that buff, recover vitals or summon. Both are set in the macro window, opened from the slot. Some functions can also act on their own (`Autocast`). Player's view: [Macros and functions](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#macros-and-functions).

## Rules

### The macro window

- **Opens** from a slot's menu: `Add Macro...`, or `Edit Macro...` on a slot that holds a macro or a function. It opens on the `Function` tab for a function's slot, else on `Macro`. The tab is not kept between openings.
- **One window.** Opened again for another slot while it is open, it shows the new slot.
- **One choice:** a slot holds a macro or a function, never both. Choosing a function empties the `Macro` tab (no icon, empty name and commands, delay 0). Choosing an icon, or typing in the name, the commands or the delay, clears the function; the icon then goes back to the main pack's icon if none is chosen.
- **`Save`** saves the one chosen, whatever tab shows; with nothing chosen, a macro. It writes to the slot and page the window was opened for, then closes the window. **`Cancel`**, Close and Escape close it with nothing saved.
- **Page lock:** while it is open the Shortcut Menu's page cannot change. It blocks nothing else: slots can still be used.
- `Hotkey` shows the slot's key as text, or `None`. Keys are set on the `Keybinds` page, not here.

### A macro

| Field | Rule | Line when it fails |
|---|---|---|
| `Macro Name` | 1 to 80 characters, spaces at both ends removed | `Enter a macro name of 1 to 80 characters.` |
| `Icon` | Any icon of the game's data, picked in the grid | `Choose an icon from the icon picker.` |
| `Commands, One per Line` | Blank lines are skipped; each line is trimmed | |
| | Each line starts with / or @ and has a command after it | `start each chat command with / or @.`, `enter a command after / or @.` |
| | `/wait` and a whole number of milliseconds, 0 to 3,600,000 (the word in any case) | `wait must be a whole number of milliseconds.`, `wait must be between 0 and 3,600,000 milliseconds.` |
| | A command line up to 500 characters | `keep each chat command within 500 characters.` |
| | Up to 128 commands and waits; up to 8,192 characters in all | `Use at most 128 commands and waits per macro.`, `Keep the macro within 8,192 characters.` |
| | At least one command (waits alone are not a macro) | `Add at least one chat command.` |
| `Extra Delay Between Commands (ms)` | Digits only, up to 7, 0 to 3,600,000 | `Command spacing must be 0 to 3,600,000 milliseconds.` |

- A line's reason is shown after "Line" and the line's number, as in "Line 3: " and the reason.
- The red line under the commands shows the first reason; a failed `Save` shows the `Macro` tab.
- **Icons:** `All Icons` lists every 32 by 32 icon of the game's data, in id order; `Your Items and Spells` lists the icons of the items the character owns and of the known spells. The search keeps icons whose id in hex, or the name of an item or spell with that icon, contains the text, case ignored. 42 icons a page (14 by 3); the pager reads like `1 / 7 · 293 Icons`.

### Running a macro, step by step

1. A press on the slot (a click or its key). If a macro already runs: `A macro is already running. Stop it before starting another.` No macro starts while an `Auto Buff` run is under way.
2. The notice "Macro: " with the name and " · running" shows; the slot pulses green (see [Shortcut Menu](shortcut_menu.md#slot-marks)).
3. The steps run in order. A command is sent exactly as if the player had typed it in chat: the client's own commands, its plugin commands and server commands all work. A line starting with / is treated as the same line starting with @.
4. At most one command is sent per drawn frame. After each command the macro waits the extra delay; a `/wait` step adds its milliseconds after that.
5. While the character is in portal space or changing worlds, the next command waits until the character is ready again.
6. After the last step: `Macro complete.`

- One macro runs at a time, on any page. Turning the page does not stop it; the green pulse shows only while its page is shown. A swap that moves its slot takes the pulse along.

### What stops a macro

| Event | Notice |
|---|---|
| A press on its slot: a click stops it at the press; its key stops it and flashes the slot red for 0.2 seconds. It does not start again | |
| Its slot cleared, dragged out, another slot dropped on it, anything saved or placed over it (element changers included) | |
| The Shortcut Menu closed; AC++ turned off | |
| The character, the server or the connection changes, or the character leaves the world | `Macro stopped: character or connection changed.` |
| A command the chat path cannot send | `Macro stopped: command could not be dispatched.` |

Escape does not stop a macro.

### The functions

The `Function Type` row has 14 cells in this order. The chosen one's name shows under the row; `Function Options` shows for those that have options.

| Function | What `Save` puts in the slot | A press |
|---|---|---|
| `Melee High`, `Melee Medium`, `Melee Low` | An attack slot of that height | In melee mode: one attack at that height |
| `Missile High`, `Missile Medium`, `Missile Low` | The same, missile | In missile mode: one attack at that height |
| `Target Self` | A Target Self slot | Completes a pending item use on the character, else selects the character |
| `Wand Spell` | A wand slot (a wand slot saved again stays as it was) | Below |
| `Element Changer` | Asks `Replace slots 1 to 7 of the top row on this page?`; `Yes` puts seven changers there, `No` changes nothing and the window stays open | [Element Changer](element_changer.md) |
| `Auto Buff` | Options `Casting Items`, `Additional Spells and Items` | [Auto Buff](auto_buff.md) |
| `Health Recovery`, `Stamina Recovery`, `Mana Recovery` | Thresholds, `Recovery Priority`, `Recovery Items` | [Recovery](recovery.md) |
| `Summon` | `Essences`, `Autofill Spirit`, `Autofill Spirit Below` | [Summon](summon.md) |

- **`Wand Spell`:** whenever the character holds a caster that has a spell of its own, every wand slot on every page takes that spell, its name and icon. With no such caster held the slots keep the last spell. A press needs that caster held and magic mode; it sends the game's use of the caster on the spell's target (the selection, as the client resolves it for any cast).
- **Saving over a slot:** a function saved on a slot that already holds the same function keeps that slot's `Autocast` and `Buff While Idle`. Anything else put in a slot starts with them off.

### Autocast

| | |
|---|---|
| Functions | `Auto Buff`, `Summon`, `Health Recovery`, `Stamina Recovery`, `Mana Recovery`. Switched in the slot's menu |
| How many | One slot per function and character, across all pages |
| When it looks | Every 0.15 seconds while the Shortcut Menu is shown and the character is in the world; never in portal space or while changing worlds; never while the menu is closed |
| Order | One queue: recovery first (health, stamina, mana; at most two looks a second), then `Summon`, then `Auto Buff` (at most one look a second). `Summon` does nothing while recovery acts or waits for its turn, or while an `Auto Buff` run or its change of mode is under way |
| Recovery | Acts when its vital, in percent, is under `Combat Threshold` in a fight or under `Non-Combat Threshold` otherwise, in any mode. A fight is an attack or cast by or at the character in the last 10 seconds |
| `Auto Buff` | Waits in a fight (10 seconds) and while a macro runs. Casts a buff that is missing or has under 5 minutes left, and with it every buff of its series under 10 minutes. With `Buff While Idle` on, while the character is idle: 20 and 25 minutes. After a run that cast nothing, or a stop by the player, it waits 60 seconds |
| `Summon` | In a combat mode, fighting a selected enemy, when the essence's cooldown has ended and no pet of the character's is out ([Summon](summon.md)) |

The full rules of each are on its own page. The marks on the slot are on [Shortcut Menu](shortcut_menu.md#slot-marks).

## What it needs from the client

- The client's chat command path, the same one typed chat uses, able to take a command from a program; the session state (in the world, portal space, a world change).
- From the game's data: the list of icon files (only 32 by 32 icons are listed), spell names and icons.
- The items the character owns with their icons, and the known spells.
- The held caster and its own spell (an item property sent with the object, no appraisal needed), and the game's use-with-target message for the wand cast.
- For each automatic function, what its page lists.

## Options and saved state

- No Settings option changes macros or functions.
- Saved with the slot, per server and character: a macro's name, icon, commands and extra delay; a function and its options; `Autocast` and `Buff While Idle`.
- The macro window's place is kept.

## Edge cases

- **Two macros:** the second press is refused with its notice; the first keeps running.
- **A macro's slot pressed by its key while the macro waits:** it stops; the key does not start it again.
- **A function chosen, then typing in the name:** the function is cleared; `Save` saves a macro.
- **`Save` with an unsaveable macro:** nothing is written; the window stays open on the `Macro` tab with the reason.
- **`Interface Scale` changed while the window is open:** the window is built again; typed text is kept.
- **A slot key pressed while a field of the window has the keyboard:** it types into the field; the slot is not used.

## Windows and pieces

- Window: [Macro window](../../standards/windows/macro_window.md), layout data in [layouts/windows/macro_window/](../../layouts/windows/macro_window/) (one state for the macro tab, empty and filled, and one for each kind of function options).
- The slots: [Shortcut Menu](../../standards/windows/shortcut_menu.md), [Slots](../08_slots.md).
- Pieces: `slot_selected` (the chosen icon or function), `attack_melee` and `attack_missile` (the attack cells), `mark_autocast`, `mark_autocast_paused`, `tooltip`.
