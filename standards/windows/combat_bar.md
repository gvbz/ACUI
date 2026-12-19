# Combat bar and jump meter

![Combat bar in missile mode: the red power bar with Speed at the left, Accuracy at the right and the green mark, three round switches under it, and the High, Medium and Low buttons at the right with Medium marked current](../images/combat_bar.png)

The combat bar sets attack speed and power and starts attacks by height. The jump meter shows how far a jump is charged.

## Layout

### Combat bar

| Part | Place and size |
|---|---|
| Window | 560 to 1170 wide, 82 high. Black ground (#000000) at 60%, the [thin border](../04_frames.md#the-thin-border) outside |
| Power bar | 10 in, 13 down, 18 high. It ends 22 before the height column, and is never wider than 1044 |
| `Speed` | Left end of the bar: the text starts 22 in, 8 past the mark at its leftmost |
| `Power` or `Accuracy` | Right end of the bar: the text ends 22 in. `Power` in melee, `Accuracy` in missile combat |
| Mark | 14 wide. The bright part of the bar ends at the value's share of the bar |
| Switches | 28 by 28, 10 apart, from 10 in and 44 down: `Auto Repeat`, `Auto Target`, `View Combat` |
| Height column | 98 wide at the right: `High`, `Medium`, `Low`, each 96 by 26, 1 apart and 1 in |

Words on the bar are bold 12/18 in #F9F9F3. The current height's button shows gold arrows.

### Jump meter

![Jump meter: a gold bar with a wavy line, the word Height at its right end](../images/jump_meter.png)

| Part | Place and size |
|---|---|
| Window | 560 to 1170 wide, 32 high. Black ground at 60%, the thin border outside |
| Bar | 10 in from both ends, 7 down, 18 high |
| `Height` | Right end of the bar |

## Pieces

| Family | Used for |
|---|---|
| `power_bar` | Combat bar's power bar, empty and full |
| `power_marker` | Mark on the power bar |
| `gem_sm` | Body of each switch |
| `sym_autorepeat_sm` | `Auto Repeat` sign, off and on |
| `sym_autotarget_sm` | `Auto Target` sign, off and on |
| `sym_viewcombat_sm` | `View Combat` sign, off and on |
| `height_btn` | Height buttons; the current height in its own two states |
| `jump_bar` | Jump meter's bar, empty and full |
| `tooltip` | Switch tooltips |

Bar pictures are as long as the longest bar. A shorter bar takes the picture's left part and its right end, never stretched. The full picture is drawn over the empty one up to the fill.

## Behavior

- **Shown** in melee and missile combat while the character option `Advanced Combat Interface` is off. Not in peace or magic mode.
- **Mark:** a click or a drag on the power bar sets it; a press on the mark keeps the point where it was taken.
- **Height buttons:** press and hold to charge an attack at that height; release anywhere to attack. Without a valid target, chat says so and no attack goes.
- **Switches** set the character options of the same names. Tooltips after half a second.
- **Jump meter** shows while jump is held and fills with the charge. With `Advanced Combat Interface` on it also shows the power bar pictures, with `Power` or `Accuracy`, while an attack charges.
- **Width:** both are sized by their left and right edges only. Width is kept per character.
- No pin or close button. Both move under the rule in [Moving and sizing](../07_windows.md#moving-and-sizing) and [snap](../07_windows.md#snapping); in the default layouts the combat bar sits on the [Shortcut Menu](shortcut_menu.md) and the jump meter on the combat bar.
- Feature pages: [Combat bar and jump meter](../../guide/features/combat_bar_and_jump_meter.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/combat_bar/`](../../layouts/windows/combat_bar/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `jump_meter` | [100%](../../layouts/windows/combat_bar/jump_meter.json), [80%](../../layouts/windows/combat_bar/jump_meter_80.json), [120%](../../layouts/windows/combat_bar/jump_meter_120.json) | [80%](../../layouts/windows/combat_bar/jump_meter_80.png), [100%](../../layouts/windows/combat_bar/jump_meter_100.png), [120%](../../layouts/windows/combat_bar/jump_meter_120.png) |
| `melee` | [100%](../../layouts/windows/combat_bar/melee.json), [80%](../../layouts/windows/combat_bar/melee_80.json), [120%](../../layouts/windows/combat_bar/melee_120.json) | [80%](../../layouts/windows/combat_bar/melee_80.png), [100%](../../layouts/windows/combat_bar/melee_100.png), [120%](../../layouts/windows/combat_bar/melee_120.png) |
| `missile` | [100%](../../layouts/windows/combat_bar/missile.json), [80%](../../layouts/windows/combat_bar/missile_80.json), [120%](../../layouts/windows/combat_bar/missile_120.json) | [80%](../../layouts/windows/combat_bar/missile_80.png), [100%](../../layouts/windows/combat_bar/missile_100.png), [120%](../../layouts/windows/combat_bar/missile_120.png) |
