# Out-of-range shading

Attack slots on the Shortcut Menu turn red while the selected enemy is out of their reach, so the player sees before pressing that the server would refuse the attack. Each range follows the server's own check for that kind of attack. Player's view: [Out-of-range shading](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#out-of-range-shading).

## Rules

### When it runs

- All of these must hold; otherwise no slot is red:
  - `Shortcut Range Indicator` is on.
  - The Shortcut Menu is shown.
  - The character is in magic, melee or missile mode, as the server confirms it.
  - The selected object is an enemy: a creature, not the character, not a player, not anyone's pet, and attackable.
  - The positions of the character and of the enemy are known.
- The check runs every 0.15 seconds while the Shortcut Menu is shown. Only slots whose state changed are drawn again.
- Only the Shortcut Menu's slots on the page shown, in the rows shown, are judged. The Auxiliary Menu is never shaded.
- A slot is red only while it is also available. A slot that is grey for another reason (wrong mode, spell not known, no caster, dead, busy) is not shaded.
- After a page change, no slot is red until the next check.

### Which slots, and their ranges

| Slot | Judged in | Distance | Limit |
|---|---|---|---|
| Spell | Magic mode | Flat (no height), center to center | min(base + skill × range per point, 75 m) |
| Wand spell | Magic mode, a caster with a spell held | Flat (no height), center to center | The same, with the caster's spell |
| Missile attack | Missile mode, a launcher wielded | With height, center to center | min(v² × 0.10204, 77.70 m), and the arc test below |
| Melee attack | Melee mode, with `Use Charge Attack` on | Cylinder distance, edge to edge | 15 m |
| Melee attack | Melee mode, `Use Charge Attack` off | None | Never red |

- A slot is red when the distance is greater than the limit. At the limit it is in range.
- Center to center means between the two objects' positions (their origins, at the feet). 77.70 m is 85 yards at the server's 1.094 yards per meter.

### Spells

- **Base range and range per point** come from the spell table.
- **Skill, spell slot:** the skill of the spell's school, counted as its starting level plus the ranks raised, without enchantments. Schools and skills: War 34, Life 33, Item 32, Creature 31, Void 43.
- **Skill, wand spell:** the held caster's item spellcraft; when it has none, the character's school skill with enchantments.
- **Judged spells:** single-target attack spells only: not beneficial, not self-targeted, with a target type, not of spell category 638, and whose first component is not 110 (the multi-target spells). Every other spell is never red.
- **Never judged:** fellowship spells (bit 13 of the spell flags; the server does not check their range) and spells with no range in the spell table.

### Missiles

- **Limit:** v is the wielded launcher's maximum velocity. A launcher with no velocity, or 0, gives 40.8 m: the server then counts a velocity of 20.
- **Arc test,** aimed at the slot's height. The shot is out of range when no arc reaches the target:
  - speed s = the launcher's velocity (20 when it has none), at most 50; gravity g = 9.8.
  - x = the flat distance.
  - y = the enemy's feet above the character's feet, plus the enemy's height ÷ 1 (High), 2 (Medium) or 3 (Low), minus 0.8454 × the character's height.
  - Heights: the model's setup height × the object's scale.
  - The arc reaches when s⁴ − g × (g × x² + 2 × y × s²) ≥ 0.
- **Fast missiles:** the server's speed bonus for the character option Use Fast Missiles is not known to the client, so the arc is judged without it. With that option on, a slot may turn red early, never late.

### The shade

- Red #D73228 at 45%, steady, over the slot's icon inside its border, under the key label and the attack height's letter. It is the same red as a stopped macro's slot.
- In the layers of a slot it is the shade, step 6 of [Slots](../08_slots.md#layers-of-one-slot).

### Item facts

- The launcher's velocity and the caster's item spellcraft come from item details the client already holds (for example from [Global Inventory](global_inventory.md)).
- Otherwise one appraisal of the item is asked, quietly: its reply opens no examine window. Each item is asked once. Until its reply, the slot is not judged.

## What it needs from the client

- The character's and the selected object's positions in meters, with height.
- Each model's setup height and radius, and each object's scale; the game's cylinder distance (edge to edge) between two objects.
- The spell table: school, base range, range per skill point, flags (beneficial, self-targeted, fellowship), target type, category and components.
- The character's magic skills: starting level, ranks raised, and the current value with enchantments.
- The wielded missile launcher; the held caster and the spell it casts.
- The appraisal reply: a weapon's maximum velocity and an item's spellcraft.
- The character option use charge attack (shown as `Use Charge Attack` on `Settings`, page `Character`).
- The combat mode as the server confirms it, the selection, and each object's creature, player, pet owner and attackable flags.

## Options and saved state

- `Shortcut Range Indicator`: on `Settings`, page `Game Play`, group `Shortcut Menu Options`. On by default. Saved per computer.
- Off: every red slot clears at once, and no distance is worked out and no appraisal is asked.
- Nothing is saved per character.

## Edge cases

- **Nothing selected, a non-enemy selected, or peace mode:** nothing is red.
- **Launcher or caster not yet appraised:** the slot stays clear until the reply.
- **Heights not known** (no setup data for a model): a missile slot is not judged.
- **Wand slot with no caster held,** or a caster with no spell: not judged.
- **Melee without `Use Charge Attack`:** melee slots are never red, at any distance.
- **Another slot kind** (items, macros, functions): never judged.

## Windows and pieces

- Window page: [Shortcut Menu](../../standards/windows/shortcut_menu.md); layout data in [layouts/windows/shortcut_menu](../../layouts/windows/shortcut_menu/).
- Slot layers: [Slots](../08_slots.md).
- The attack slots and the attack itself: [Combat bar and jump meter](combat_bar_and_jump_meter.md), [Macros and functions](macros_and_functions.md), [Shortcut Menu](shortcut_menu.md).
- No piece of its own: the shade is a color.
