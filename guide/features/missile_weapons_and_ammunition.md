# Missile weapons and ammunition

A bow, crossbow or atlatl used from a Shortcut Menu slot also wields its ammunition: the ammunition placed above it in the same column. A press on another weapon's slot in a combat mode changes weapon, ammunition and combat mode in one safe sequence through peace mode. Player's view: [Missile weapons and ammunition](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#missile-weapons-and-ammunition).

## Rules

### Telling items apart

From the object's public description, with no appraisal:

| Item | Rule |
|---|---|
| Launcher (bow, crossbow, atlatl) | Can be wielded in the missile weapon place and has an ammunition kind |
| Thrown weapon | Missile weapon place, no ammunition kind: not a launcher, takes no ammunition |
| Ammunition | Can be wielded in the ammunition place; its ammunition kind must equal the launcher's exactly |
| Weapon | Can be wielded as a melee, missile or two-handed weapon, or held (a caster) |
| A weapon's mode | Missile for a launcher or thrown weapon, magic for a held caster, melee for a melee or two-handed weapon |

### The ammunition above

- The ammunition of a weapon slot is found in the same column, in the rows above the weapon's row, among the rows shown, counted upward. The first slot whose carried item is ammunition of exactly the launcher's kind wins; anything else is passed over.
- Different ammunition per slot: the same bow in two columns, with different ammunition above each.

### A press from peace mode (or with nothing to swap)

When the press does not need the sequence below:

1. The launcher is used as any item slot's item: wielded.
2. If it was not wielded before and there is ammunition above it, that ammunition waits for the launcher's swap to end. Without ammunition above, the launcher is wielded alone and nothing is said.
3. On each read of the character's state after the press (every 0.15 seconds), once no equipment swap is pending:
   - the launcher was not wielded: nothing more;
   - the ammunition is already worn: nothing;
   - the worn ammunition is of the same class (another stack of the same arrows): nothing, the worn stays;
   - other ammunition is worn and the character is not in peace mode: nothing;
   - otherwise the ammunition above is wielded in the ammunition place.
4. If the swap has not ended 20 seconds after the press, the ammunition is dropped from the wait.

A press on the slot of the weapon already wielded puts it back in the main pack, as a double click in the inventory would.

### The sequence through peace mode

**When:** the character is in a combat mode the server confirmed (melee, missile or magic), the pressed weapon is not wielded, and one of these holds:

- it is a launcher and another weapon is held (another launcher included, of the same kind too);
- it is a launcher, nothing is held, and ammunition of another kind is worn (no shared kind);
- it is a weapon that is not a launcher (with a mode), and a launcher is held.

Between two weapons that are not launchers the press is an ordinary item use.

**Steps,** each sent only after the one before was confirmed:

| Step | Sent | Waits for | Gives up after |
|---|---|---|---|
| 1 | Peace mode | The server's peace mode and no swap pending | 10 seconds |
| 2 | The weapon: a launcher is wielded straight into the missile weapon place when a launcher is held or other ammunition is worn; otherwise it is used as an item, which picks the place and puts away what is held | No swap pending; the weapon must then be worn | 20 seconds |
| 3 | Launchers only: the ammunition above, when there is one and the worn ammunition is of another class or none is worn | No swap pending; that ammunition must then be worn | 20 seconds |
| 4 | The weapon's mode, once, only if the character is still in peace mode | The server's answer | 5 seconds |

- **No fitting ammunition** at step 3 (none above, and none worn that fits the launcher): the sequence ends, the character stays in peace mode, and the notice `You are out of ammunition!` shows.
- **Worn ammunition that fits** and nothing above of another class: the worn stays; step 3 is skipped.
- **Step 4 skipped** when the player changed the mode meanwhile.
- **Gives up** at any step's time limit, when the weapon is no longer carried, or not wielded after step 2, or when the character dies or leaves the world. Nothing more is sent.

### Presses during the sequence

- A press on the slot of the weapon the sequence is bringing in is dropped, and with it any press kept before.
- A press on another weapon's slot is kept, the last one only, and run as a new press of its slot when the sequence has ended, however it ended.
- A press on any other slot is used at once and does not touch the sequence.

### Counts and running out

- An ammunition slot shows the total of every matching carried stack, as any stacking item slot ([Shortcut Menu](shortcut_menu.md#slot-marks)). With none carried it shows `0` and is drawn not available: `None available in your inventory.`
- A launcher slot shows no count.

## What it needs from the client

- For each carried item: its valid wield places, its current wield place, its ammunition kind, its class id (to tell two stacks of one class), and who wields it.
- The combat mode the server confirmed, and the mode the client asked for last.
- Whether an equipment swap is pending (the client's own swap sequencing that puts away a conflicting item before a wield).
- The game's messages to change combat mode, to wield an item at a place, and to use an item.

## Options and saved state

- No option turns it off; it works from any Shortcut Menu slot while the menu is shown.
- Nothing of its own is saved: the slots and their order are the Shortcut Menu's.

## Edge cases

- **Weapon in a row not shown, pressed by its key:** no rows above it are shown, so no ammunition is taken.
- **Ammunition slot with a different kind above** (quarrels above a bow): passed over; the search goes on upward.
- **Worn ammunition of another class in a combat mode** (Fire Arrows worn, plain Arrows above): never changed outside the sequence; within it, changed in peace mode.
- **The Shortcut Menu closed:** nothing waits and nothing runs.

## Windows and pieces

- Window: [Shortcut Menu](../../standards/windows/shortcut_menu.md), layout data in [layouts/windows/shortcut_menu/](../../layouts/windows/shortcut_menu/).
- Slots: [Slots](../08_slots.md). No piece of its own.
