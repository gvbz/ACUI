# Summon

A Shortcut Menu function for summoning essences. The slot keeps a list of essences, uses the first one when pressed, moves on to the next when one is spent or gone, and can summon by itself during a fight (`Autocast`) and refill the essence with an Encapsulated Spirit while at peace (`Autofill Spirit`). Player's view: [Summon](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#summon).

## Rules

### The slot and its essences

- Made by `Summon` in the [macro window](macros_and_functions.md). `Function Options` holds `Essences`, `Autofill Spirit` and `Autofill Spirit Below`.
- **An essence** is an item of the summoning essences' shared cooldown group, 213, as sent with the object (no appraisal needed). Only essences can be added to `Essences`.
- **`Essences`:** `Add Selected Item` adds the one item selected in the Backpack, at the end, once. `Set as Default` moves the selected row to the top. `Remove` takes it off. The top row is the default, marked `Default`. A listed essence that is not carried stays, with `Not Carried` at its right.
- **The slot's look:** the default essence's icon without its level number (the item's overlay), its uses left, its cooldown cover, and the marks. With no essence listed, the essences' own purple underlay icon with nothing on it. Its tooltip title is `Summon`.

### Which essence

1. The default (the top row) is the one used.
2. When the default is not carried, or has 0 uses left, the next listed essence after it that is carried and has uses becomes the default. The entries before it move to the end, in their order, so the list never turns back by itself. The new order is saved.
3. This is checked every 0.15 seconds while the Shortcut Menu is shown, and only in the world.
4. A press then works as an item slot of the default: it uses a carried item of the default's kind (class id, item type and name), the default item itself first, else the one with the lowest id, passing over spent ones.

### A press

- A click or the slot's key uses the essence, as any item slot would ([Shortcut Menu](shortcut_menu.md#item-slots)). The server makes the pet.
- Not available: `None available in your inventory.` with no essence listed or none carried with uses; `This item cannot be used.`; `Cannot act while dead.`; `Waiting for the current action.`
- The cooldown does not block a press; the server answers it.

### Autocast

Switched in the slot's menu. One `Summon` slot per character can have it on, across all pages.

It uses the default essence when all of these hold, looked at every 0.15 seconds while the Shortcut Menu is shown:

1. The character is in the world, alive, and in melee, missile or magic mode as the server confirmed it.
2. **Fighting:** the selected object is a creature that can be attacked, and since it was selected (and since the combat mode was entered) the character has sent a melee or missile attack or a harmful spell at it, or cast a spell at it through the held caster. A new selection, no selection, the creature's death or leaving the combat mode starts this again.
3. The client is not busy (no use under way, no equipment swap pending).
4. **No pet out:** no living creature in the world has the character as its pet owner. There is no timer for the pet's life: the slot waits until the pet is gone from the world.
5. At least 3 seconds since its last use.
6. The essence is carried, is an essence, and has uses left; its shared cooldown has ended; the game allows its use.
7. No recovery function acts or waits for its turn, and no `Auto Buff` run or its change of mode is under way.

- **A refusal for a requirement** turns `Autocast` off for that slot: a chat line from the server within 5 seconds of the use saying that a skill, attribute or level is too low, a skill must be specialized, or the character must be of a heritage or mastery to use it. Other refusals change nothing.
- **Mark:** `mark_autocast` at the top left; `mark_autocast_paused` (red) in its place in peace mode.

### Autofill Spirit

A check box of the slot's options, with `Autofill Spirit Below` (1 to 49).

1. Only in peace mode as the server confirmed it, alive, with the client not busy, and at least 3 seconds after the last refill.
2. For each `Summon` slot with it on, on any page: the default essence is carried and has a count of uses, and its uses left are fewer than `Autofill Spirit Below` and fewer than full.
3. The carried Encapsulated Spirit with the lowest object id (class id 0xC14D) is used on the essence: the game's use-with-target message, spirit on essence. One refill per look.
4. With no spirit carried the notice `No Encapsulated Spirit Available in Inventory` shows once for that slot; again only after a spirit was found.

- **Mark:** `mark_spirit` at the bottom left while it is on.
- Same queue rule as `Autocast`: it waits while recovery or an `Auto Buff` run has the queue.

## What it needs from the client

- For each carried item: class id, name, icon, overlay and underlay, item type, uses left and full uses, its shared cooldown id.
- The running cooldowns, as enchantments from the server.
- The combat mode the server confirmed; the selected object and whether it is a creature that can be attacked; the character's own attacks and harmful spells sent at it, and casts through a caster at it.
- The creatures in the world with their pet owner, to see the character's pet.
- The server's chat lines, to hear a refusal.
- The messages to use an item and to use one item on another.

## Options and saved state

| Setting (per slot) | Default | Range |
|---|---|---|
| `Essences` | Empty | Essences only |
| `Autofill Spirit` | Off | |
| `Autofill Spirit Below` | 10 | 1 to 49 |
| `Autocast` (slot menu) | Off | One slot per character |

- All are saved with the slot, per server and character.
- A new slot's `Autofill Spirit Below` starts at a per-computer value, 10, which has no Settings control.

## Edge cases

- **Default spent while others are carried:** the next one becomes the default at the next look, within 0.15 seconds.
- **Out of the world:** the list is not reordered.
- **Every listed essence spent or gone:** the slot shows the default's uses (0, red) or is not available; `Autocast` waits.
- **Pet out:** `Autocast` waits however long the pet lives.
- **`Autofill Spirit` on an essence with no count of uses:** nothing is done.
- **The Shortcut Menu closed:** neither `Autocast` nor `Autofill Spirit` runs.

## Windows and pieces

- Windows: [Shortcut Menu](../../standards/windows/shortcut_menu.md), [Macro window](../../standards/windows/macro_window.md) (states summon and summon filled in [layouts/windows/macro_window/](../../layouts/windows/macro_window/)).
- Pieces: `mark_autocast`, `mark_autocast_paused`, `mark_spirit`, `list_box`, `slider_track`, `check_on`, `check_off`.
- Slot marks and counts: [Shortcut Menu](shortcut_menu.md#slot-marks).
