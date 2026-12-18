# Recovery

Three Shortcut Menu functions, `Health Recovery`, `Stamina Recovery` and `Mana Recovery`, that bring a vital back up with a kit, a spell, or food and potions. With `Autocast` on, each acts by itself when its vital drops below a threshold; a press acts once. Player's view: [Recovery](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#recovery).

## Rules

### When it acts

- **Autocast:** the slot's vital, as a share of its maximum, is strictly under `Combat Threshold` during a fight, or under `Non-Combat Threshold` otherwise. A fight is an attack or a harmful spell sent by the character at a creature, a hit or evade at the character, a spell resisted, a harmful enchantment received, or health lost, in the last 10 seconds. During an [Auto Buff](auto_buff.md) run, or its way there or back, `Non-Combat Threshold` is used, fight or not.
- **A press** (a click on the slot or its key): one action for its vital, whatever the thresholds. Nothing when the vital is full. A recovery slot is always available, also while an Auto Buff run is under way.
- The client looks at most twice a second (every 0.5 seconds), while the Shortcut Menu is shown and not in portal space. A press looks at once.
- **One action per look**, for the first vital that needs one: health, then stamina, then mana. After an action, the next look is 0.5 seconds after its answer.

### Which method

- `Health Recovery` uses its `Emergency` list while health is under `Emergency Below` (when that is not 0), and its `Normal` list otherwise. The other two have one list.
- The methods of the list in force are tried from the top; the first that is on and can act is used.

| Vital | Methods, in their first order |
|---|---|
| Health | `Healing Kit`, `Stamina to Health`, `Mana to Health`, `Heal Self`, `Food or Potion` |
| Health, `Emergency` list | `Stamina to Health`, `Mana to Health`, `Heal Self`, `Food or Potion`, `Healing Kit` (off) |
| Stamina | `Stamina Kit`, `Revitalize Self`, `Food or Potion` |
| Mana | `Mana Kit`, `Stamina to Mana`, `Food or Potion` |

A method cannot act when:

| Method | Cannot act when |
|---|---|
| Kit | No kit of this vital in `Recovery Items` is carried |
| `Food or Potion` | No food or potion of this vital in `Recovery Items` is carried with its cooldown over |
| Any spell | No level of it is known; not in peace, magic, melee or missile mode; no caster held and no caster of `Recovery Items` carried |
| `Stamina to Health`, `Stamina to Mana` | Stamina under 20% |
| `Mana to Health` | Mana under 20% |
| Any | The server refused it in the last 30 seconds |

- **Entries** are tried in the list's order. A kit, food or potion entry stands for every item of its kind (the same item class): the added item itself first, else the one with the lowest id. A protected item is used like any other.
- **Kits** are used on the character, in any mode. **Food and potions** are used.
- **Spells:** the highest-power known spell of the family, by name: the family's name with I to VI, its level VII name, or "Incantation of" and the family's name.

| Method | Family name | Level VII |
|---|---|---|
| `Stamina to Health` | Stamina to Health Self | Rushed Recovery |
| `Mana to Health` | Mana to Health Self | Energize Vitality |
| `Heal Self` | Heal Self | Adja's Intervention |
| `Revitalize Self` | Revitalize Self | Robustification |
| `Stamina to Mana` | Stamina to Mana Self | Meditative Trance |

Families are told apart by name because the spell table shares one category between some of them. There is no skill margin: the highest known level is cast.

### Casting a spell

- In magic mode with a caster held, the spell goes at once. Otherwise the client takes the way [Auto Buff](auto_buff.md) uses: peace mode first (from melee or missile mode), the first carried caster of `Recovery Items` wielded if none is held, magic mode, then the spell; each step after the server confirms the one before.
- The caster stays held in magic mode while any function still needs to act. When none does, the client goes back to peace mode, puts back what was held, and takes the starting mode again. Started in magic mode with a caster held: nothing is put back.
- The player changing the mode or the held item meanwhile leaves everything as it is.
- A mode change not confirmed in 6 seconds, or a wield not done in 20 seconds, is given up.

### Answers

- Success, or no answer in 10 seconds: done.
- Fizzle (error 0x402, or the fizzle chat line): cast again, four casts in all.
- Busy (0x1D): sent again every 0.3 seconds for up to 5 seconds.
- Missing components (0x400), not enough mana (0x401), any other refusal, or an action that could not be sent: the method is held back for 30 seconds, and the next look goes on to the next method.

### Nothing can act

The notice "Warning: could not find a way to regain vital 'Health'" (or 'Stamina', 'Mana') shows at the top of the screen when that state starts, and again every 30 seconds while it lasts. A press in that state shows it at once.

### One queue

- Recovery comes first: health, stamina, mana, then Auto Buff, then the other automatic actions (Summon's `Autocast`, Auto Combine, Recharge Equipment). While a recovery action or its way is under way, or one is waiting for its turn, those wait.
- During an Auto Buff run, recovery acts between its spells. Before each spell it looks at once, unpaced; every function under its threshold acts first, one action at a time.
- During an Auto Buff run, stamina and mana are looked at even without an `Autocast` slot: the first slot of that function on any page is used (its `Autocast` on or off), else one with the default options. With no `Recovery Items`, its casters are the run's `Casting Items`. Health is not.
- Recovery does not wait for a running macro.

### Waits

It waits while the character is out of the world or dead, an item is dragged, a use on a target is pending, a series of moves runs, a vendor, trade or salvage window is open, a cast, use, swap or mode change is not answered, or an Auto Buff spell is out or its way to or from the run is under way.

## What it needs from the client

- Current and maximum health, stamina and mana.
- The known spells and their names and power from the game's spell table.
- The carried items with item type, class, object description flags (a kit has the healer flag, bit 16), cooldowns, and whether the item is a caster.
- An item's boost: which vital it restores and by how much (the item properties 89 and 90). The server sends them only in an appraisal, so the client asks for a quiet appraisal (no examine window) when an item is added, and remembers the answer per item and per item class.
- The server's answer to each use or cast, the fizzle chat line, the confirmed combat mode, and the held items.
- The fight facts listed in [Auto Buff](auto_buff.md).

## Options and saved state

| Option | Range | Default |
|---|---|---|
| `Combat Threshold` | 5 to 95%, steps of 5 | Health 45, Stamina 45, Mana 30 |
| `Non-Combat Threshold` | 5 to 95%, steps of 5 | 45 for all three |
| `Emergency Below` (`Health Recovery` only) | 0 to 95%, steps of 5; 0 is off | 15 |
| `Recovery Priority` | Each method once, on or off; `Move Up`, `Move Down`, `Turn On or Off`. `Health Recovery` shows `Normal` or `Emergency` | The orders above, all on except `Healing Kit` in `Emergency` |
| `Recovery Items` | `Add Selected Item`, `Remove`. Rows end in `Caster`, `Kit` or `Food or Potion` | Empty |
| `Autocast` (slot menu) | One slot per function and character | Off |

- `Add Selected Item` takes the one item selected in the Backpack when it is a caster, a kit of this vital, or a food or potion that restores this vital (a positive boost). Until the item's boost is known it is not taken.
- Options and items are kept with the slot, per character. A saved value outside its range is moved to the nearest step; a list missing a method gets it at the end, on.
- The slot menu of a recovery slot: `Edit Macro...`, `Autocast`, `Set Key...`, `Clear Slot`.

## Edge cases

- A press with the vital full: nothing, no notice.
- A listed item not carried stays in the list, drawn as not available.
- All methods off or held back: the warning notice.
- A food with a running cooldown is passed over for another item of its class.
- The way to a cast given up: the method is held back for 30 seconds, and what was wielded goes back.

## Windows and pieces

- [Macro window](../../standards/windows/macro_window.md), `Function` tab with `Health Recovery`, `Stamina Recovery` or `Mana Recovery`; layout data [health_recovery](../../layouts/windows/macro_window/health_recovery.json), [health_recovery_filled](../../layouts/windows/macro_window/health_recovery_filled.json), [stamina_recovery](../../layouts/windows/macro_window/stamina_recovery.json), [mana_recovery](../../layouts/windows/macro_window/mana_recovery.json) in [layouts/windows/macro_window/](../../layouts/windows/macro_window/).
- [Shortcut Menu](../../standards/windows/shortcut_menu.md) for the slot. With `Autocast` on, the slot shows `mark_autocast`, always.
- Related: [Auto Buff](auto_buff.md), [Protected items](protected_items.md).
