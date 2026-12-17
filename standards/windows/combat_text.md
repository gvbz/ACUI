# Scrolling Combat Text and health bars

![A gold damage number, 847, rising above a monster, with the monster's small red health bar under it](../images/combat_text.png)

Two pieces drawn over the world during a fight: damage numbers that rise above a monster and fade, and a small health bar above each monster the player attacks.

## Layout

Both keep one size at every `Interface Scale`: they are drawn as at 100%.

### Combat text

| Part | Value |
|---|---|
| Font | Quattrocento Bold |
| Damage number | 28, face shaded from `#FFECAA` at the top of the glyphs to `#B08034` at their foot |
| Critical hit | 42, `#FFD66E` to `#D63E1E`, a soft glow in `#FF781E` |
| `EVADE`, `RESIST` | 15, capitals, 2 between the letters, the damage number's gold |
| Damage taken | 28, `#FF826E` to `#AA1E1A`, above the character |
| Dark edge | `#140E08`, 2 wide (3 on a critical hit) |
| Start | 4 above the monster's health bar when it has one, else 4 above the selection brackets |
| Rise | 60 over 1.2 seconds, fading out over the last 0.4 seconds |
| Stacking | A new number pushes the older ones up by one line (half of each number's size plus 8) over 0.1 seconds |
| Limits | 6 numbers a monster, 48 in all; none past 50 m |

A hit of 0 shows `0`.

### Health bar

| Part | Value |
|---|---|
| Bar | 64 by 8 as drawn, no text |
| Place | Centered above the top of the monster's selection sphere, over the selection brackets, on whole pixels |
| Fill | The full bar cut from the right at the monster's share of health; full while no share is known |
| Limits | 16 bars, nearest first, within 50 m |

## Pieces

| Piece | Used for |
|---|---|
| `worldbar_health` | Health bar: `empty` under, `full` over it, cut at the health share |

The numbers are text, not pieces.

## Behavior

- **Options:** `Scrolling Combat Text` and `Health Bars Above Mobs` on Settings, Game Play. Both on by default, saved per computer, acting at once.
- **A bar appears** on the first attack sent at a monster. It goes at death, when the monster leaves view or passes 50 m, and 15 seconds after the last attack or health change. A new attack shows it again. Regeneration keeps it up.
- **Numbers follow the monster.** From its death they stay where it stood until they fade. A monster killed by its first hit shows the number where it stood.
- Neither takes a click. [Hide UI](../07_windows.md#hide-ui) hides both.

## From the game

- **Which monster a hit belongs to.** A server that sends each monster's health change with its object id gets a number on every monster hit, ring spells and damage over time included; the client asks for these changes only while an option is on. Other servers: only the selected monster gets numbers, read from the chat's combat lines. Evades, resists and hits of 0 go on the selected monster.
- **Health share:** from the same health changes, or the selected monster's health. Without the server's health changes, only the selected monster shows a bar.
- **Damage taken** comes from the chat's combat lines.
