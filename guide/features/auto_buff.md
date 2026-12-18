# Auto Buff

A Shortcut Menu slot that buffs the character with no spell list to keep: it works out the buffs from the spells the character knows and the skills it has, casts them in a fixed order at the highest level it can cast reliably, and can keep them up by itself. Player's view: [Auto Buff](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#auto-buff).

## Rules

### The list of buffs

A spell is a buff the run may cast when it is known, has the spell table's beneficial flag (0x4) and self-target flag (0x8), lasts 300 seconds or more (or has no end), and is not a fellowship spell (bit 13 of the spell flags). Banes and Impenetrability count too: Item Enchantment spells, beneficial, not self-targeted, of the categories 160 to 189 or 449, 458, 464, 467, 477, 480, 498, 503. They are cast with the character as the target, and the server puts them on every worn piece of armor, clothing and shield.

Spells are grouped into families by their spell category. The run casts these families, in this order (spell category numbers in brackets):

| Group | Families, in order |
|---|---|
| 1. Magic | Creature Enchantment mastery (43), Focus (9), Willpower (11), Mana Conversion mastery (51), Life Magic mastery (47), Item Enchantment mastery (45), War Magic mastery (49), Void Magic mastery (645). A mastery only when its skill is trained or specialized; Focus and Willpower always |
| 2. Other | Strength (1), Endurance (3), Coordination (7), Quickness (5); the mastery of every other trained or specialized skill, in order of the skill's id; Regeneration (93), Rejuvenation (95), Mana Renewal (97), Armor (115); the protections against acid (101), bludgeoning (103), cold (105), lightning (107), fire (109), piercing (111), slashing (113) |
| 3. Armor | Impenetrability (160); the banes of acid (162), bludgeoning (164), cold (166), lightning (168), fire (170), piercing (172), slashing (174) |
| 4. Auras | Caster held: Hermetic Link (195), Spirit Drinker (695), Defender (156). Melee or missile weapon held (thrown weapons too): Blood Drinker (154), Heart Seeker (152), Swift Killer (158), Defender (156). Nothing held: none |
| 5. Added | The entries of `Additional Spells and Items`, in the list's order |

- **Skill masteries.** A skill's mastery family is the category that raises it. Category→skill id: 17→45, 19→47, 21→3, 23→46, 25→5, 27→9, 29→10, 31→44, 33→12, 35→13, 37→6, 39→7, 41→15, 43→31, 45→32, 47→33, 49→34, 51→16, 53→14, 55→29, 57→18, 59→30, 61→28, 63→27, 65→20, 67→21, 69→22, 71→35, 73→23, 75→36, 77→24, 205→19, 216→39, 218→37, 221→38, 593→41, 645→43, 665→52, 668→49, 671→50, 674→48, 677→51, 696→54. Several categories of retired weapon skills point at the skill that replaced them; a skill with several is given each, lowest category first.
- **Trained** means the skill's advancement class is trained or specialized.
- A family appears once, in its first place.

### Which level

- The school of a spell maps to a skill: War Magic, Life Magic, Item Enchantment, Creature Enchantment, Void Magic. A family whose school skill is not trained or specialized is not cast.
- Of the known spells in the family, the run casts the one of highest power (spell difficulty) that is at most the school skill's current, buffed value less 30. A tie on power takes the higher spell id. No level fits: the family is not cast.
- The level is worked out again at the family's turn, so the masteries and attributes cast first can raise the level of the later families.
- An added spell stands for its whole family: it is cast at the level the same rule picks, not at the level that was added. An added spell's family that the run already casts is not cast twice. Added spells may be short (no 300 second minimum).
- An added item is used, not cast: as a double-click would use it, once, when carried and its cooldown is not running.

### A press

- A press (a click on the slot or its key) casts the whole list, whether or not each buff is already on, and uses every added item that can be used now. With nothing to cast it does nothing and shows nothing.
- While it runs the text "Buffing: 3 of 12" (the entry in progress, counted from 1, of the entries to cast) shows at the pointer, and the slot shows the running look of a macro.

### Casting

1. Each entry is sent only after the server answered the one before.
2. **Fizzle** (the server's error 0x402, or the chat line "Your spell fizzled." before an answer with no error): the same spell is sent again, up to three more times, then passed over.
3. **Busy** (error 0x1D): the same spell is sent again every 0.3 seconds, for up to 5 seconds from its first send, then passed over.
4. **Missing components** (0x400), **not enough mana** (0x401), any other refusal, or **no answer in 10 seconds**: the entry is passed over. The client does not check components or mana itself.
5. An added item not carried, or with its cooldown running, is passed over.
6. The run goes on to its last entry; a failure never ends it.
7. Before each spell, the [recovery](recovery.md) functions look at the vitals at once; one under its threshold acts first, and the spell waits until they are done.

### A caster for the run

- The run uses the caster held, listed or not. With none held, it wields the first carried entry of `Casting Items`, the top row (the default) first. With neither: a press shows the notice `No Casting Item Available` and does nothing; Autocast waits.
- The run can start from peace, magic, melee or missile mode. The way to it, each step after the server confirms the one before:

| Start | Way to the run | Way back after it |
|---|---|---|
| Magic mode, caster held | Starts at once | Nothing |
| Peace mode, caster held | Magic mode | Peace mode |
| Peace mode, no caster | Wield the caster, magic mode | Peace mode, held items back |
| Melee, missile, or magic with no caster | Peace mode, wield if needed, magic mode | Peace mode, held items back, the starting mode again |

- What was held (the weapon first, then the shield or other off-hand item) is remembered and put back one item at a time, each after the server's answer. A caster that took an empty hand goes back into the main pack. Worn ammunition is never changed. A protected caster is used like any other.
- If the player changes the mode or what is held during the run, nothing is put back.
- A mode change not confirmed in 6 seconds, or a wield not done in 20 seconds, is given up and the way back starts.

### Autocast

- `Autocast` and `Buff While Idle` are rows of the slot's right-click menu. `Buff While Idle` can be turned on only while `Autocast` is on, and goes off with it. One `Auto Buff` slot per character can have `Autocast`; the row is not available on the others.
- With `Autocast` on, the client looks once a second, while the Shortcut Menu is shown and not in portal space.
- **Due:** a buff is due when the character has no enchantment of the spell's category with the same or higher power (from anyone), or the best one has less than the limit left. The limit is 5 minutes; 20 minutes while idle on a slot with `Buff While Idle`. A spell whose own duration is short is due only under half its duration, if that is less than the limit. An enchantment with no end is never due.
- **Banes and Impenetrability:** the server does not report their time on the armor, so their time is counted from the run's own last successful cast of that spell, with the spell table's duration, on a clock that runs only while the character is in the world. A spell the run never cast is due.
- **Added items:** due when carried, the cooldown not running, and the item's spell due by the same rule.
- When at least one entry is due, the run takes every entry due within 5 more minutes (10 minutes; 25 while idle with `Buff While Idle`), in list order, and casts only those.
- **Idle:** in peace, magic, melee or missile mode, not moved since the last look, and no fight for 30 seconds.
- **Waits** while the character is out of the world or dead, a mode change is pending, a fight is on (an attack or a harmful spell sent by the character at a creature, a hit or evade at the character, a spell resisted, a harmful enchantment received, or health lost, in the last 10 seconds), a run, a macro or a recovery action is under way, a cast or use is not answered, or a vendor, trade or salvage window is open.
- **Holds:** a spell family Autocast just cast is not looked at again for 60 seconds. A slot whose Autocast run cast nothing, or whose run the player stopped, or whose wield or mode change was given up, is not run again for 60 seconds.

### Stops

A run, or its way there, ends early on: a press on its slot or its key; Escape (before any window closes); the slot cleared, moved or given something else; the Shortcut Menu closed; AC++ turned off; the character leaving the world or dying; the server confirming a mode other than magic. The cast already sent is not taken back. The way back then runs as above. While a run is under way no other Shortcut Menu slot is taken, except a recovery slot.

## What it needs from the client

- The spell table from the game's data: each spell's school, category, power, flags, duration and name.
- The known spells, and each skill's advancement class and current buffed value.
- The character's active enchantments with category, power and remaining time; which are harmful, vitae or cooldowns.
- The server's answer to each cast or use (success or the error code), and the chat lines for fizzles and resisted spells.
- The confirmed combat mode, a request to change it, and the held and wielded items with their wield places.
- Item cooldowns, an item's spell, whether it is usable, whether it is a caster.
- Who attacked the character and when, and the character's own last attack.
- A server that puts banes and Impenetrability cast at the character on the worn armor, as ACE servers do.

## Options and saved state

| Option | Where | Default | Rule |
|---|---|---|---|
| `Casting Items` | Macro window, `Function` tab | Empty | Casters only. Top row is the default (`Set as Default`) |
| `Additional Spells and Items` | Macro window, `Function` tab | Empty | `Add Selected Spell`: a known self buff, bane or Impenetrability selected in the Spellbook. `Add Selected Item`: a usable item that carries a spell and is not a caster. Rows end in `Spell`, `Item` or `Not Carried` |
| `Autocast` | Slot menu | Off | One slot per character |
| `Buff While Idle` | Slot menu | Off | Only with `Autocast` |

All four are kept with the slot, per character. The end times of banes and Impenetrability are kept per character, shared by every `Auto Buff` slot, with the character's in-world clock.

## Edge cases

- A listed caster that is not carried stays in the list and is passed over.
- The game's data not loaded: no spell has facts, so nothing is cast.
- A bane cast by hand, by another player, with no armor worn, armor changed after the cast, a dispel, or a longer duration from the server's augmentation: not known to the run's record; it casts by its own record.
- Buffs from items (no end) are never recast.
- A fight during a run does not stop it; the fight only keeps Autocast from starting.

## Windows and pieces

- [Macro window](../../standards/windows/macro_window.md), `Function` tab with `Auto Buff`; layout data [auto_buff](../../layouts/windows/macro_window/auto_buff.json) and [auto_buff_filled](../../layouts/windows/macro_window/auto_buff_filled.json) in [layouts/windows/macro_window/](../../layouts/windows/macro_window/).
- [Shortcut Menu](../../standards/windows/shortcut_menu.md) for the slot, its menu and its running look. The slot shows the game's Creature Enchantment skill icon.
- Marks on the slot: `mark_autocast` while `Autocast` is on and a run could start now; `mark_autocast_paused` while it is on and could not (no caster, wrong mode, not in the world); `mark_buff_idle` while `Buff While Idle` is on.
- Related: [Recovery](recovery.md), [Shortcut Menu](shortcut_menu.md), [Slots](../08_slots.md).
