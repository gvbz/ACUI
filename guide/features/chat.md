# Chat windows and filters

AC++ draws the main chat window and up to four more chat windows, each showing its own choice of channels, and adds 32 line filters that keep combat and casting spam out of the windows where it is not wanted. Every window can type and send, select and copy text, start a tell from a name, and turn coordinates into links that set the destination. Player's view: [Chat](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#chat), [Chat windows](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#chat-windows), [Chat filters](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#chat-filters).

## Rules

### Windows

- Five windows, numbered 0 (the main window) and 1 to 4. The main window is always open. Windows 1 to 4 open and close from the right-click list on the destination box, their own Close button, and the key commands Chat Window 1 to Chat Window 4 (Alt+1 to Alt+4 in the game's default keys). A chat window's title is always Chat Window: and its number; a title the player sets by chat command is kept by the game but not shown.
- Each window keeps the last 120 lines routed to it, oldest dropped first. A closed or minimized window keeps receiving, so opening it shows its recent lines.
- A window moves and sizes only while Left Control (the key command Quick-Show Pinned Windows (Hold)) is held, locked interface or not: a band of 16 on every edge sizes it, the rest moves it, the title bar included. Without the key every click goes to the text, the buttons and the input. The windows snap, sit behind other windows and are never closed by Escape.
- The first place comes from the [default layout](../../layouts/defaults/) for the screen; with none, from where the game's own chat window stood.

### Lines

- A line goes to a window when the window's routing has the line's channel (below), no filter hides it there, and, for this client, no Lua plugin hides it. Routing and filters are decided once, when the line arrives: changing a box later does not move lines already shown.
- Text is the game's chat font at `Chat Font Size`, one font pixel to one screen pixel. It does not follow `Interface Scale`; the frame, buttons and input row do. Lines wrap to the window's width and are wrapped again when the width, the font or the scale changes, never otherwise.
- **Sender names:** a click starts a tell only when it lands on the sender's name itself (the first place that name appears in the line, case kept). The sender is clickable on speech, tell, emote, allegiance, fellowship and channel lines, never on the player's own. The click puts "@tell Name, " in that window's input with the caret after it and gives it the keyboard; in a window whose input is hidden it goes to the main window's input.
- **Coordinates** in a line are links, blue with a line under them, while AC++ is on: one to three digits with up to six decimals, N or S, a comma, semicolon or space, the same for E or W, case ignored, not glued to other letters or digits. Values over 102 are not links. Up to 64 links in a line. A click sets the destination and centers the Map page on it without opening it ([Map and Atlas pages](map_and_atlas.md)).
- **Selecting and copying:** a drag across lines selects text over several lines. Ctrl+C in a line copies the selection, or that line when nothing is selected. A right click on a line opens `Copy Selection` (only when the window holds a selection), `Copy Message`, `Copy Chat Window` (every line of that window, one per line).

### Scrolling

- At the bottom, the view stays at the bottom while lines arrive. Scrolled up, it stays on the same lines: new lines do not move it, and when old lines are dropped the view moves with them.
- A line arriving while scrolled up shows the jump button (a gold down arrow). It and a send go to the bottom; reaching the bottom by wheel or scrollbar hides it. A window whose lines fit is always at the bottom. The wheel scrolls 28 screen pixels a notch. The scrollbar shows only when there is something to scroll. When lines are wrapped again while scrolled up, the line at the top stays at the top.

### Input and sending

- Each window has its own input and its own history of the last 100 sent lines (Up and Down; Down with no older line recalled, or past the newest, clears the input).
- `Begin Chat` (Enter) gives the keyboard to the main input. `Toggle Chat Entry` (Tab) gives it to the input used last, or the main one when that window is closed or has no input; pressed in an input, it leaves it. Escape leaves the input and keeps the text. A click elsewhere leaves it too.
- Enter or `Send` sends with that window as the source. Afterwards the keyboard stays in the input when the character option `Stay in Chat Mode After Sending` is on, else it goes back to the game.
- Typing "/r", "/rp" or "/reply" followed by a space turns into "@tell <last sender>, "; "/mr" and "/pr" do the same for the last monarch and patron tell. Nothing happens when there is no such sender.
- `Hide Chat Window Inputs`: windows 1 to 4 have no input row; their lines run to the bottom. The main window keeps its input. Turning it on takes the keyboard from those inputs.

### Destination box and its lists

- The main window's destination box shows the destination's short name: `Chat`, `Fell`, `Alg`, `Vas`, `Pat`, `Mon`, `Gen`, `Trade`, `LFG`, `RP`, `Soc`, `Tell`, `Olt`.
- **Left click:** 14 check boxes in two columns of seven, filled row by row in this order: `Squelch (ignore) Selected`, `Tell to Monarch`, `Tell to Selected`, `Tell to Patron`, `Chat to All`, `Tell to Vassals`, `Tell to Fellows`, `Tell to Allegiance`, `Tell to General Chat`, `Tell to Trade Chat`, `Tell to LFG Chat`, `Tell to Roleplay Chat`, `Tell to Society Chat`, `Tell to Olthoi Chat`. The one in use is checked.
- With another creature selected, the first row reads "Squelch (ignore) <name>" (checked while squelched) and `Tell to Selected` reads "Tell to <name>". Without one, both are gray. An Olthoi character can use only `Chat to All`, `Tell to Selected` and `Tell to Olthoi Chat`; any other character all but `Tell to Olthoi Chat`. Gray rows do nothing.
- A click on a row sets the destination (the squelch row squelches or unsquelches the creature) and closes the list. A click outside, Escape or a click on the box closes it.
- **Right click:** `Chat Window 1` to `Chat Window 4`, a line, `Hide Chat Window Inputs`. A click acts at once and the list stays open until a click outside or Escape.

### Expand and Minimize (main window)

- **Expand** grows the window by half the screen's height: downward when its top is in the screen's top half and its bottom is above the screen's foot, else upward; kept on screen. A second press restores the height and the top (as a share of the screen's height) and keeps the current width.
- **Minimize** hides all five windows and leaves a 32 by 32 frame with one button at the bottom left of the main window's place. The button's sign is gold, and green (#3CC850) once a line arrives for a window that was open. The button, `Begin Chat`, `Toggle Chat Entry` and the chat window keys bring the windows back (a chat window key also opens its window).

### Opacity

Only the ground fades; text, frame and buttons stay solid. A window uses `Active Opacity` while the pointer is over it or its input has the keyboard, else `Inactive Opacity`. Active is never below Inactive: raising Inactive above Active raises Active with it, lowering Active below Inactive lowers Inactive.

### Channels

Settings, `Chat`: a row per channel and a check box per window (`Main`, then `Chat Window` 1 to 4). A box is checked when the window routes every chat message type of that channel; it sets or clears them all. The main window always shows Gameplay (`Always`, no box).

| Channel | The game's chat message types | Checked at first in |
|---|---|---|
| Gameplay | 0, 5, 13, 20, 23, 24, 25, 31 | Main |
| Combat | 6, 21, 22 | Main, 4 |
| Magic | 7, 17 | Main, 4 |
| Area Speech | 2, 12 | none |
| Tells | 3, 4 | 1 |
| Allegiance | 10, 11, 18 | 1 |
| Fellowship | 19 | 1 |
| General, Trade, LFG, Roleplay | 27, 28, 29, 30 | none |
| Society | 32 | none |
| Errors | 26 | none |
| Assessment Notices | 16 | none |
| Plugin Chat | this client's plugin lines | Main |

The main window's first routing also passes types 1, 8, 9, 14 and 15, which have no row.

### Filters

Under the channels, seven headings and 32 filters, each with a box per window. A filter only hides: an unchecked box hides the lines it matches in that window. Several unchecked filters that match one line all hide it, with one exception: a line that any filter under `You Cast` or `Others Cast` matches is decided by those filters alone, and `All Casts` acts only on cast lines none of them match. "From the server" means a line with no sender; case is ignored except where marked.

| Heading | Filter | Matches a line from the server that | Shown at first in |
|---|---|---|---|
| `Attacks on You` | `Spell Damage` | is type 7 and contains " you for " | 4 |
| | `Melee and Missile Damage` | is type 21 and contains " for " | 4 |
| | `You Evaded` | is type 21 and starts "You evaded " | 4 |
| | `You Resist a Spell` | starts "You resist the spell cast by " | 4 |
| | `Fails to Affect You` | contains " fails to affect you" | 4 |
| | `Periodic Damage` | starts "You receive " and contains "damage." or "periodic harm" | 4 |
| `Attacks on Your Target` | `Damage` | is type 22 and contains " for " | Main, 4 |
| | `Your Spell Resisted` | contains " resists your spell" | 4 |
| | `Your Attack Evaded` | is type 22 and contains " evaded your attack" | 4 |
| | `Death Messages` | is type 0 and is a kill line (below) | 4 |
| `Misc` | `All Casts` | is type 7 and contains " cast" | 4 |
| | `Spell Words` | is type 17, from anyone | none |
| | `Burned Components` | starts "The spell consumed the following components" | 4 |
| | `Aetheria Surge` | starts "Aetheria surges on " | 4 |
| | `Cloak` | starts "Your cloak " or "The cloak of " | 4 |
| | `Dirty Fighting` | starts "Dirty Fighting! " | 4 |
| | `Salvage` | is type 25 and starts "You obtain " | Main |
| | `Spell Expired` | contains " has expired." | 4 |
| `You Cast` | `You Cast` | is type 7 and starts "You cast " | Main |
| | `You Fail to Affect` | starts "You fail to affect " | Main |
| | `Spell Fizzle` | is exactly "Your spell fizzled." | Main |
| | `Self Buffs` | starts "You cast " and contains " on yourself" | Main |
| | `Heal Self` | starts "You cast " and contains " and restore " | Main |
| | `Your Damage Spells` | contains " points with " and starts "You " (case kept) or "Critical hit! You " | Main |
| `Others Cast` | `Drain Spells on You` | contains " and drains " | 4 |
| | `Regen Spells` | contains " and restores " | Main |
| | `Stamina Regen Spells` | contains " points of your Stamina" | Main |
| `Recharge` | `Healing Kits` | starts "You " and contains " heal " (both case kept), or contains " heals you for " | Main |
| | `Periodic Healing` | starts "You receive " and contains "periodic healing" | Main |
| | `Food and Potions` | starts "The " and contains " points of your " | Main |
| `Messages` | `NPC Tells` | is a tell (3) from an NPC | 1 |
| | `Vendor Tells` | is a tell (3) from a vendor | 1 |

The sender's kind for the last two, names compared with case ignored: "You" or the character's own name is a player; else the first object in the world with that name that is a player, a vendor, or a creature that can be given to or targeted makes it a player, a vendor or an NPC; else a fellowship member's name is a player.

**Kill lines:** a line that ends with " apart!", " in twain!", " through!", " fiery end!", " cold!", " icy death!", " oozing mass!", " twisted corpse!", " next Morningthaw!", " with dire consequences!", " death several times over!", " ancestors feel it!", " lifestone flinches!" or " died!"; starts with "Blistered by ", "Electricity " or "You killed "; contains "torn to ribbons", "killing blow nearly turns", "fatally punctured", "perforated corpse", "sharp, stabbing pain", "lifeless pulp", " shattered by ", "deafening silence", "to cinders", "incinerated by", "seared corpse", "frozen fate", "liquified by", "strength dissolves", "coruscates over", "dessicated by", "strength withers", "utterly destroyed by", " killed by ", "obliterate " or "obliterates "; contains "force of", then any text, then " assault"; or contains "smite " or "smites ", then any text, and ends with " mightily!".

## What it needs from the client

- The game's chat messages with their chat message type, sender name and text, routed per window by type, and the game's chat colors and chat font.
- Sending chat to each destination, squelching, and the last tell, monarch tell and patron tell senders.
- The selected object, the world's objects with their names and kinds (player, vendor, creature), the fellowship's members, the character's heritage (Olthoi) and the character option `Stay in Chat Mode After Sending`.
- A shared destination store for coordinate links ([Compass and Remote Arrow](compass.md)).
- This client's Lua plugins can also force, hide or color lines per window and have their own channel; a client without plugins leaves out the Plugin Chat row.

## Options and saved state

| Option | Where | Default | Range |
|---|---|---|---|
| Channel boxes | Settings, `Chat` | The table above | Per window |
| Filter boxes | Settings, `Chat` | The table above | Per window |
| `Inactive Opacity`, `Active Opacity` | Settings, `Chat`, `General Options` | 50%, 50% | 0 to 100% by 1 |
| `Chat Font` | Settings, `Game Play` | `Arial` | `Arial`, `Courier New`, `Palatino Linotype`, `Tahoma`, `Times New Roman` |
| `Chat Font Size` | Settings, `Game Play` | By screen layout: `Medium` at 1,920 × 1,080, `Large` at 2,560 × 1,440 and 3,440 × 1,440, `Extra Large` at 3,840 × 2,160 | `Tiny` to `Extra Large` |
| `Hide Chat Window Inputs` | Right-click list | On | On or off |

- AC++ puts its channel routing and opacity in place once per computer, on its first start, and only when both are still the game's own starting values; the chat font only where the player has none.
- `Defaults` on Settings, `Chat` asks "Set every option on this page to its default?" (`Defaults`, `Cancel`) and puts back the channels, filters, opacity and chat font above. It does not touch `Hide Chat Window Inputs`.
- **Per computer:** channels, filters, opacity, font, `Hide Chat Window Inputs`, the windows' places and sizes, and the expanded state with what a second press restores. **Per character:** which of windows 1 to 4 are open, and whether chat is minimized.

## Edge cases

- A window closed while its input has the keyboard gives the keyboard back to the game and closes its open list.
- The game clearing a window's lines empties it and puts it at the bottom. Entering the world again rebuilds every window's lines from the game's store.
- Keys are not taken while another text field has the keyboard, while a key is being bound, or while the interface is hidden.
- With AC++ off the game's own chat windows are used and the filters do nothing.

## Windows and pieces

- Window page: [Chat windows](../../standards/windows/chat.md); layout data: [layouts/windows/chat/](../../layouts/windows/chat/); settings: [Settings](../../standards/windows/settings.md).
- Pieces: `input` (destination box and input), `button_red` (`Send`), `winbtn_expand`, `winbtn_minimize`, `winbtn_close`, `winbtn` (jump button and the minimized frame's button), `menu_frame` and `hairline` (the lists), the chain scrollbar pieces such as `scroll_chain_track_tile`.
- Chat font and colors: [Text](../09_game_art.md#text).
