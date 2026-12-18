# Scrolling Combat Text and health bars

Damage numbers rise above a monster the player hurts and fade out; the damage the player takes rises above the character in red. A small health bar shows above each monster the player is fighting. Both are drawn over the world, take no clicks and keep one size at every `Interface Scale`. Player's view: [Scrolling Combat Text and health bars](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#scrolling-combat-text-and-health-bars).

## Rules

### What shows

| Event | Shown | Where | Look |
|---|---|---|---|
| The player's melee or missile hit | The damage | The monster | Gold; a critical hit larger, orange to red, with a glow |
| The player's spell damage, drains included | The damage | The monster | Gold; a critical hit as above |
| Damage over time on a monster (nether, Aetheria, bleeding) | The damage | The monster | Gold, never critical |
| A hit of 0 | 0 | The monster | Gold |
| The monster evades the player's melee or missile attack | `Evade`, in capitals | The monster | Smaller, gold, spaced letters |
| The monster resists the player's spell | `Resist`, in capitals | The monster | As `Evade` |
| Any damage to the player: melee, missile, spell, drain, damage over time | The damage | Above the character | Red |

Sizes, colors and edges are on the [combat text page](../../standards/windows/combat_text.md). Nothing else shows: no healing, no misses by monsters, no evades or resists by the player.

### Telling a hit of 0 from an evade

The game's combat result for the player's melee or missile attack carries the defender's name and the damage. A result of 0 is a hit of 0 when the player's own hit line for that monster's name came just before it; otherwise it is an evade.

### Which monster a number belongs to

A chat line names a monster only by name, so the client must decide which monster of that name gets the number. There are two ways, chosen by what the server offers.

**Exact,** on a server that can send each creature's health changes by object id:

1. While the option is in effect, the client asks the server for these health changes.
2. Each of the player's damage lines (or melee and missile results) is paired with a health loss of the same amount on a monster of that name within 50 m, at most 0.2 seconds apart in either order. The oldest unpaired loss is taken first. The number goes on that monster.
3. **Killing blow:** the loss the server applies can be smaller than the line's amount. When no equal loss comes, the line takes the smaller loss on a monster of that name nearest in time. This happens at once when every monster of that name within 50 m is dying, else when the 0.2 seconds are over. The number shows the line's amount.
4. A health loss no line of the player's takes within 0.4 seconds is dropped. Health gains never count.
5. Lines with no loss (evades, resists, hits of 0, a loss that never came) use the selected rule.

**Selected,** on any other server, and for the lines in step 5:

1. Nothing selected: nothing shows.
2. The selected object must be a monster of the line's name within 50 m: a creature, not a player, not a pet, not a corpse.
3. Melee and missile hits and evades show only when the player's last melee or missile attack was sent at the selected monster.
4. Spell damage, resists and damage over time show when the selected monster is the only one of that name within 50 m.
5. With others of that name nearby, damage over time shows nothing. Spell damage and resists show only for the first line after a cast sent at the selected monster, when:
   - that last cast was a single-target spell (a bolt, arc, streak or strike, or a spell of another school with one target; never a ring, volley, blast or wall) that has had no line yet, and
   - every other cast sent in the 5 seconds before it was single-target and got its line.
   One line per cast. Casts are remembered 10 seconds, at most 16. Helpful spells are not counted as casts.

### Motion

1. A number starts just above the monster's health bar when it has one, else just above the selection brackets; the player's numbers start above the character's head.
2. It rises for 1.2 seconds and fades over the last 0.4 of them, then goes.
3. A new number on the same monster pushes the older ones up one line, easing in over 0.1 seconds.
4. At most 6 numbers a monster: the oldest of that monster goes first. At most 48 in all: the oldest goes first.
5. Numbers follow a living monster. From its death they stay where it stood until they fade. The client keeps the monster's place from the moment it knows the monster was hit, so a monster killed by its first hit still has its number where it stood.
6. Numbers more than 50 m from the character are not drawn.

Distances, rise and line spacing: [combat text page](../../standards/windows/combat_text.md).

### Health bars

1. **A monster is marked** by the first melee attack, missile attack or targeted spell sent at it, whatever sent it. Only attackable monsters: not players, not pets, not dying, not corpses. Helpful spells and untargeted spells mark nothing. Every later attack at a marked monster is noted.
2. **A mark ends** at the monster's death (a health of 0, the dying motion, or a corpse), when the server deletes the object, at a portal or world change, at logout and at a character change.
3. **A marked monster has a bar** while all of these hold:
   - it is not dead;
   - it is drawn (not hidden, its place in view);
   - it is within 50 m of the character;
   - less than 15 seconds have passed since the later of the last attack sent at it and the last change of its health share (regeneration counts, so it keeps the bar up);
   - the server sends every nearby creature's health, or the monster is selected.
4. At most 16 bars, the nearest first.
5. **Fill:** the monster's share of health. Full while no share is known. Any share above 0 keeps at least one pixel of fill.
6. A new attack on a monster whose bar went shows it again.

## What it needs from the client

- The game's combat result for the player's attacks (defender's name, damage, critical) and the system chat lines of the combat and magic kinds: the player's spell damage, drains and resists, damage over time on monsters, and every kind of damage to the player. Damage over time on monsters only shows when the server sends those lines.
- Every game action the client sends, to see melee, missile and spell attacks and their targets; the spell table's helpful flag and each spell's form, to tell single-target spells.
- The objects around the character: name, type, whether a player or a pet, dying or a corpse, position, and deletion.
- The current selection, and the server's health updates for the selected creature, as in retail.
- Each creature's top: the top of its selection sphere from the game's setup data, as the selection brackets use it.
- Portal and world changes, logout and character changes.
- For the exact way and for bars on every monster: a server that offers each creature's health changes by object id and every nearby creature's health. This is an extension of this client's own server, announced in its capability answer. A client for other servers uses the selected rule and bars on the selected monster only.

## Options and saved state

| Option | Default | Saved |
|---|---|---|
| `Scrolling Combat Text` on Settings, `Game Play` | On | Per computer; acts at once |
| `Health Bars Above Mobs` on Settings, `Game Play` | On | Per computer; acts at once |

Both act only while AC++ is on. With an option off, nothing is read for it, its numbers are dropped, and the client stops asking the server for the health changes it needed.

## Edge cases

- **Portal:** every number and every waiting line or health loss is dropped.
- **Leaving the world, or the option off:** numbers dropped.
- **Several monsters of one name, no server extension:** only the selected monster gets numbers, and only under the cast rules above; ring and volley damage shows nothing.
- **The monster dies before its place is known:** the number goes where the client last had it.
- **The monster leaves view or passes 50 m:** its bar goes at once and comes back when it returns within the 15 seconds.
- **More than 16 marked monsters in reach:** the farthest have no bar.
- [Hide UI](../../standards/07_windows.md#hide-ui) hides both; turning AC++ off hides both.

## Windows and pieces

- [Combat text page](../../standards/windows/combat_text.md): sizes, colors, start points, limits.
- Layout data: [layouts/windows/combat_text/](../../layouts/windows/combat_text/).
- Pieces: `worldbar_health_empty` under `worldbar_health_full`, the health bar. The numbers are text, not pieces.
