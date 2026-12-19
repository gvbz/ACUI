# Combat bar and jump meter

The combat bar shows in melee and missile combat. It sets how hard (melee) or how accurately (missile) the character attacks, starts an attack at a chosen height, and holds three combat switches. The jump meter shows how far a jump is charged while the jump key is held. Both take the place of the game's own combat and power bar windows while AC++ is on. Player's view: [Combat](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#combat), [Combat bar](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#combat-bar).

## Rules

### When they show

- **Combat bar:** shown while the character is in melee or missile combat mode and the character option `Advanced Combat Interface` is off. That option is on `Settings`, page `Character`. Hidden in peace mode, in magic mode and while that option is on. It follows the mode at once.
- **Jump meter:** shown while the jump charge is above 1%. With `Advanced Combat Interface` on, it also shows in melee or missile mode while an attack charges, while an attack request is out, or while an attack repeats. A jump takes the meter over an attack.
- When AC++ is turned off, the game's own combat window comes back as the game shows it for the mode.

### The power bar

- One value from 0 to 1, the mark: the power (melee) or accuracy (missile) the player asks for.
- The word `Speed` stands at the bar's left end; `Power` in melee or `Accuracy` in missile combat at its right end.
- **The bright part** shows the attack's charge while an attack charges, has been sent, or repeats. Otherwise it shows the mark. It ends at the value's share of the bar's length: at the left end at 0, at the right end at 1.
- **The mark** (`power_marker`) sits at the mark's value: its left edge at value × (bar length − mark width).
- **A press on the bar** moves the mark. A press on the mark itself keeps the point where it was taken; a press elsewhere takes the mark by its middle. The drag follows the pointer: value = (pointer − bar's left − grab point) ÷ (bar length − mark width), held between 0 and 1. The release sets the last value.
- **The game's power keys** step the mark: round it to the nearest sixth, then move one sixth up or down. Seven places, 0 and 1 included.

### Attacks

- **Press and hold** `High`, `Medium` or `Low`: the attack height becomes that height and the charge starts from 0. **Release** anywhere, on the button or off it, ends the hold. Losing the pointer's hold counts as a release.
- **The charge** grows with time held: seconds ÷ 1, or ÷ 0.8 in the dual wield stance, at most 1.
- **The power sent:**

| `Advanced Combat Interface` | Power sent at the release |
|---|---|
| Off | The larger of the mark and the charge |
| On | The charge |

- The attack is sent when the charge reaches the power to send and the server reports no attack in progress. A quick click therefore attacks at the mark: the bar keeps filling to the mark after the release, then the attack goes.
- The request carries the target, the height and the power. The target is the selected object, or the creature or player it is attached to, as a weapon in their hand.
- **Current height:** the button of the last height used shows the gold arrows (`height_btn_current`, `height_btn_current_hover` under the pointer), whether the attack came from the bar, a key or a slot. A held button shows `height_btn_held`.
- **The game's attack keys** work as the buttons: hold a height key to charge, release it to attack.
- **Shortcut Menu attack slots** `Melee High` to `Missile Low` act as a press released at once: the height is set, the charge fills to the mark, then the attack goes. A melee slot is available only in melee mode and a missile slot only in missile mode. See [Shortcut Menu](shortcut_menu.md) and [Out-of-range shading](out_of_range_shading.md).
- No attack starts in peace or magic mode, or in portal space.

### Repeat attack

- With `Auto Repeat` on, an attack repeats at the same height and power: after each attack the bar refills, and the charge it shows stops at the mark (at the last power sent with `Advanced Combat Interface` on).
- With `Advanced Combat Interface` off, moving the mark during a repeat sends the new power once, when the current attack ends.
- The repeat stops when the server reports an attack error, or when the target can no longer be attacked.
- Selecting another object during a repeat cancels the attack. With `Auto Repeat` on and the new selection attackable, the attack goes at the new target as soon as the character is ready.

### The three switches

- `Auto Repeat`, `Auto Target` and `View Combat`, left to right. A click turns the matching character option on or off and sends it to the server: auto-repeat attacks, auto-target, and keep combat targets in view. These are the same options as on `Settings`, page `Character`, group `Character Behavior`.
- On: `gem_sm_on` with the lit symbol (`sym_autorepeat_sm_on`, `sym_autotarget_sm_on`, `sym_viewcombat_sm_on`). Off: `gem_sm_off` with the dark one (`sym_autorepeat_sm_off`, `sym_autotarget_sm_off`, `sym_viewcombat_sm_off`). Hover and held looks: `gem_sm_off_hover`, `gem_sm_on_hover`, `gem_sm_held`, `gem_sm_on_held`.
- After 0.5 seconds over a switch, a one-line tooltip with its name. Pressing the switch closes it.

### Jump meter

- Hold the jump key (Space): the charge rises from 0 to 1 over 1 second. Release: the character jumps with that charge, and the meter empties and hides.
- The bar (`jump_bar_empty` under `jump_bar_full`) fills from the left to the charge's share. The word `Height` stands at its right end.
- With `Advanced Combat Interface` on and no jump held, the meter shows the power bar pictures (`power_bar_empty`, `power_bar_full`) with `Power` or `Accuracy`, filled with the attack's charge.

### Moving and sizing

- While Left Control is held, presses on the power bar, the height buttons and the switches do nothing, so both windows can be moved and sized.
- Each is sized by its left and right edges only. See the [window page](../../standards/windows/combat_bar.md#behavior).

## What it needs from the client

- The combat mode as the server confirms it: peace, melee, missile or magic.
- The character options advanced combat interface, auto-repeat attacks, auto-target and keep combat targets in view, and a way to change one and send it to the server.
- The current stance, to know the dual wield stance.
- The attack requests for melee and missile (target, height, power) and the cancel attack request.
- The server's attack events: an attack started, an attack done with its error code, and whether an attack is in progress.
- The selected object, and whether the character can attack it.
- The jump key's state, whether the character stands on the ground, and the jump request with its charge.
- Whether the character is in portal space.

## Options and saved state

- No option of its own. The switches are the character's options, kept by the server.
- The combat bar's width and the jump meter's width, and both places, are kept per character, with the other window places.

## Edge cases

- **Released early:** the attack still goes, at the mark, once the charge reaches it.
- **Not ready** (in the air, or the character's combat pose not ready): no charge builds, and the time waiting does not count. A held attack starts its charge again from 0 once the character is ready. When the character cannot attack, an attack already sent or repeating is canceled.
- **Jump released in the air:** no jump; the charge drops to 0.
- **Mode change:** the bar hides with the mode. In magic mode neither the bar nor the game's spell bar shows.
- **No target, or one that cannot be attacked** (nothing selected, the character itself): no attack is sent, and chat shows `You must select a valid combat target before attacking`. With `Advanced Combat Interface` off the line comes at the press and no charge starts. With it on the charge starts, so a target can still be selected during it; the line comes when the attack would go.

## Windows and pieces

- Window page: [Combat bar and jump meter](../../standards/windows/combat_bar.md), with the sizes, places and text styles.
- Layout data: [layouts/windows/combat_bar](../../layouts/windows/combat_bar/), states melee, missile and jump meter.
- Pieces: `power_bar_empty`, `power_bar_full`, `power_marker`, `height_btn_ready`, `height_btn_hover`, `height_btn_held`, `height_btn_current`, `height_btn_current_hover`, the switch pieces above, `jump_bar_empty`, `jump_bar_full`, `tooltip`.
- Attack slots: [Shortcut Menu](../../standards/windows/shortcut_menu.md), [Macros and functions](macros_and_functions.md).
