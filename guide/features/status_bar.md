# Status bar

The status bar shows seven signs for the character's state at a glance: the connection, spells in effect, vitae, burden, a chess game, and a log off button. A click on a sign opens what it stands for. Beside it, the plugin bar holds the client's plugins as icons, and short notices appear at the top center of the screen. Player's view: [Status bar](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#status-bar), [Plugin bar](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#plugin-bar), [Notices](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#notices).

## Rules

### The signs

Left to right, each with its tooltip. Every sign is worked out once a frame from what the client knows.

| Sign | Tooltip | State |
|---|---|---|
| Link | `Link Status` | Red: not connected, or 20 s or more since the last valid packet, or packet loss 10% or more, or a known ping of 1000 ms or more. Else yellow: 5 s or more without a packet, loss 2% or more, or ping 300 ms or more. Else green |
| Beneficial spells | `Beneficial Spells in Effect` | Blue while at least one counted beneficial spell is on the character, else off |
| Harmful spells | `Harmful Spells in Effect` | Red while at least one counted harmful spell is on the character, else off |
| Vitae | `Vitae` | Rose while the character has vitae (its multiplier below 0.999), else off |
| Burden | `Character Information` | Green under 100% of capacity, yellow from 100%, red from 200% |
| Chess | `Chess` | On while a chess game is in progress, else off |
| Log off | `Log Off` | Always gold |

- **Packet loss:** packets sent again over all packets sent (first sends plus resends), counted over the last 10 seconds.
- **Counted spells:** not vitae, not spell 666, not a cooldown, and a spell id below 0x8000. The same filter as the game's own indicators.
- **Burden:** the encumbrance the server sent for the character (else the burden on the character's object) over the capacity. Capacity is buffed Strength × (150 + 30 × carrying capacity augmentations), with at most 5 augmentations counted and Strength at least 1.

### Clicks

A sign acts on release with the pointer still on it.

| Sign | Click |
|---|---|
| Link | Opens the `Link Status` window, or closes it when open |
| Beneficial, harmful | Opens the effects window on that list. The other sign switches the window to its list; the same sign again closes it |
| Vitae | Does what a click on the game's own vitae sign does |
| Burden | Opens the Character section of the main menu window on the page that section last showed (its key page the first time); a second click closes it |
| Chess | Opens the AC++ chess window |
| Log off | Asks first in a question window: title `Log Off`, text `This will exit your character from the game world.`, buttons `Ok` and `Cancel`. `Ok` logs off as the game's own button does; `Cancel` or Escape does nothing |

The game's own keys for the two spell pages and the link status page open the same AC++ windows.

### Effects and Link Status windows

- **Effects:** one window for both lists. It lists one spell per spell category: the one with the highest power, and on equal power the one applied later. Rows are sorted by spell name, case-sensitive. Times show only while the character option for spell durations is on. A row's click selects it and shows its description. Layout: [effects](../../standards/windows/effects.md).
- **`Link Status`:** shows the meaning of the three colors, the packet loss with two decimals, and the ping in whole milliseconds, `????` before the first answer. While it is open the client asks the server for a ping at once and then every 5 s. Layout: [link_status](../../standards/windows/link_status.md).

### Notices

- **What:** the game's short center-top messages (for example the server's "You're too busy!"), and AC++'s own, such as `Coordinates copied.` or the reason a Shortcut Menu slot cannot act. Only while AC++ is on; with it off the game shows them its own way.
- **Lines:** up to 4, newest on top. A message equal to the top line does not add a line; it restarts that line's time. Trailing spaces are trimmed; an empty message shows nothing.
- **Time:** each line is fully shown for 4 s, then fades out over 1 s, and is gone after 5 s.
- **Place:** centered across the screen, the first line's top 18 below the top edge. When the vitals sit at the top center (they overlap the band from 225 left to 225 right of the center, and from 18 to 90 below the top), the lines start 6 below the vitals instead.
- **Look:** bold 17 on lines 24 high, 2 apart, with a 1 px black outline, in the client's notice yellow. A line wider than 1100 (or the screen) is cut.
- Drawn over the world and under every window; they take no clicks.

### Plugin bar

- **Entries,** in the client's own plugin order: the `Plugin Manager` first, then each enabled plugin and the plugin windows the client lists with them. Each icon is the plugin's own picture; one without gets a stock emblem (a gear for the `Plugin Manager`).
- **Click:** opens or closes that plugin's window (the first entry opens or closes the `Plugin Manager`). A slot whose window is open has a gold outline. When a click opens a plugin window, the AC++ windows are moved behind the plugin windows so it is not covered.
- **Drag** an icon onto another place to change the order, under the moving rule ([Interface layout](interface_layout.md#moving-and-sizing)): only with the Quick-show key held or the interface unlocked.
- **`Minimize`** hides the slots and keeps the buttons. **`Pin`** hides the frame, ground and buttons; the slots still take clicks. Minimized and pinned together, `Minimize` alone stays visible so the bar can come back without Quick-show.
- The client's own options `Show plugin bar` and `Horizontal plugin bar` show or hide the AC++ bar and set its direction. The client's own bar is hidden while AC++ is on, and from the moment it is about to come on.
- The first time, the bar starts at the default layout's place.

## What it needs from the client

- The connection's state: connected or not, the time since the last valid packet, packets sent and resent per second, and the round trip of a ping request.
- The list of enchantments on the character with each spell's id, category, power, whether it is beneficial, vitae or a cooldown, and its start and duration; the spells' names and descriptions from the game files.
- The vitae multiplier, the encumbrance value, buffed Strength and the carrying capacity augmentations; whether a chess game is on; the character option for spell durations.
- The client's log off step, and the game's own vitae and chess signs to pass a click to.
- The messages the game shows at the top center of the screen.
- For the plugin bar: the client's plugin list, order, icons, open windows and its show and direction options. This client has a Lua plugin system; another client would list its own add-ons or leave the bar out.

## Options and saved state

| Option | Default | Range |
|---|---|---|
| `Show plugin bar` (client's plugin options) | The client's | On, off |
| `Horizontal plugin bar` (client's plugin options) | The client's | On, off |

- The status bar's place is kept per character with the other standing pieces; the effects and `Link Status` windows' places too.
- The plugin bar's place, pin and minimized state are kept per computer.
- Notices and the signs keep nothing.

## Edge cases

- **No connection:** the link sign is red.
- **No vitals known yet:** burden counts with a Strength of 100 and no augmentations.
- **The effects window open on one list when that sign is clicked again:** it closes. A spell that ends while selected loses its selection.
- **Many notices at once:** only the newest 4 are kept.
- **Hide UI:** notices that arrive while hidden are dropped, not shown later.
- **Log off asked while the question cannot open** (no AC++ layer): nothing happens.

## Windows and pieces

- [status_bar](../../standards/windows/status_bar.md), layout data in [layouts/windows/status_bar](../../layouts/windows/status_bar/).
- [effects](../../standards/windows/effects.md) ([layouts/windows/effects](../../layouts/windows/effects/)), [link_status](../../standards/windows/link_status.md) ([layouts/windows/link_status](../../layouts/windows/link_status/)).
- [plugin_bar](../../standards/windows/plugin_bar.md) ([layouts/windows/plugin_bar](../../layouts/windows/plugin_bar/)).
- Each sign is drawn on a button (`status_btn_ready`, `status_btn_hover`, `status_btn_held`) with the picture for its state:

| Sign | Pieces by state |
|---|---|
| Link | `status_sym_link_green`, `status_sym_link_yellow`, `status_sym_link_red` |
| Beneficial spells | `status_sym_beneficial_blue`, `status_sym_beneficial_off` |
| Harmful spells | `status_sym_harmful_red`, `status_sym_harmful_off` |
| Vitae | `status_sym_vitae_rose`, `status_sym_vitae_off` |
| Burden | `status_sym_burden_green`, `status_sym_burden_yellow`, `status_sym_burden_red` |
| Chess | `status_sym_chess_on`, `status_sym_chess_off` |
| Log off | `status_sym_logoff_gold` |
