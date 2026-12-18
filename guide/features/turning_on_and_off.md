# Turning AC++ on and off

AC++ is a switch: on, the client draws the AC++ windows and uses the AC++ key set; off, it shows the game's own interface and keys as before. It is on at the first start, the choice is remembered, and the plugins that AC++ replaces are turned off while it is on and given back when it goes off. Player's view: [Introduction](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#introduction), [How to enable or disable](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#how-to-enable-or-disable), [Important Notes](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#important-notes).

## Rules

### The switch

- The switch is one entry, `AC++`, in the client's `Plugin Manager`, with an on/off switch and a description. It cannot be uninstalled.
- With nothing saved, it is on.
- The client reads the wanted state every frame and acts on a change only while the character is in the world, one frame after the game's own interface has set up its windows. A change made at character selection waits for the next world entry.
- AC++ works only in the desktop client, not in the VR or mobile modes.

### Turning on, in this order

1. **Keys.** The current keys are stored as the game's key set and the AC++ key set is made active. If keys cannot be changed now (the key editing described under Edge cases), nothing else happens.
2. **Plugins.** The state of each of Waypoint, Action Deck, Third Eye and Global Inventory is stored, then each is turned off.
3. **Game windows.** Of the game windows that are always on screen (radar, side vitals, indicators, toolbar, main chat, chat windows 1 to 4), each one AC++ replaces and that is visible now is hidden and remembered.
4. **AC++ windows.** The AC++ windows come on, and Hide UI is ended if it was on.

### While on

- A replaced plugin that is turned on again (by the player or a plugin) is turned off again at once. The Action Deck's switch in the `Plugin Manager` is drawn disabled, with the tooltip `AC++ replaces the Action Deck.`
- A game window that AC++ replaces stays hidden even when the game would show it.
- When the game would open one of its own pages, AC++ opens its own window for it instead (see the table).
- Logging out removes the AC++ windows; the next world entry brings them back.

### Turning off, in this order

1. The AC++ windows go (each keeps its saved state) and Hide UI is ended. The game windows hidden in step 3 above are shown again.
2. Each replaced plugin is set back to the state stored when AC++ came on; a plugin whose state is already that is not touched.
3. The AC++ key set is stored and the game's key set is made active again.

### What AC++ replaces

| Game interface | AC++ |
|---|---|
| Toolbar with its shortcut rows | Target window and Shortcut Menu |
| Combat window (spell bar, melee and missile bar), power bar | Combat bar and jump meter |
| Vitals windows | Vitals |
| Indicators | Status bar |
| Main chat and chat windows 1 to 4 | AC++ chat windows |
| Radar | Compass |
| Inventory, skills, spells, social, quests, books, options, world, effects, link status and chess pages | Main menu window sections, effects window, `Link Status` window, chess window |
| Examine window and the other windows the server opens | AC++ versions (see [Vendor, trade, salvage, loot and examine](vendor_trade_loot.md)) |
| Plugin bar | AC++ plugin bar |
| Center-top messages, the name under the pointer in the world | AC++ notices and tooltip |
| Plugins Waypoint, Action Deck, Third Eye, Global Inventory | Turned off while AC++ is on, so they do not act beside AC++'s own features |

The game's Character Information page opens nothing while AC++ is on.

### The first AC++ key set

The first time AC++ comes on, it has no key set of its own yet:

- If the player's keys are exactly the game's defaults (nothing changed, nothing blocked), the AC++ key set starts as the AC++ defaults ([Settings and keys](settings_and_keys.md#rules)).
- Otherwise it starts as a copy of the player's keys: B is moved to `Backpack` (taken from any other command with the same chord), the commands AC++ removes are dropped, and the AC++ commands are added. A few of them get a default key only where that key is still free, for example Ctrl+F on `Find Target` and Alt+X on `Hide UI`; the rest start with no key.

### First start

At the first start, before anything is saved, the client picks a default layout for the size of the game picture and gives its `Interface Scale` and `Chat Font Size`. This is chosen once. See [Interface layout](interface_layout.md#rules).

## What it needs from the client

- A way to keep a per-computer on/off choice, and a list of the client's plugins with their on/off state. In this client the switch is an entry in its Lua plugin manager; another client can use any setting.
- Two complete key sets that can be stored and swapped, each with every command's keys and the blocked keys.
- Control over the visibility of each window of the game's own interface, and a hook where the game opens one of its pages, so another window can open instead.
- The session state (in the world or not) and whether a vendor, trade, loot, salvage or house window is open.
- A local line in the chat log, sent to no one.

## Options and saved state

| Option | Default | Saved |
|---|---|---|
| `AC++` (Plugin Manager entry) | On | Per computer |

Also saved per computer: each replaced plugin's state from before AC++ came on (kept so a restart with AC++ on still knows what to give back; removed when AC++ goes off), both key sets, which one is active, and the chosen default layout.

## Edge cases

- **A window holds the switch.** While a vendor, trade, loot or salvage window, the house window, or key editing (the Keybinds page, or the game's own keyboard window) is open, the switch waits. Once, when it starts to wait, the chat log gets a local system line naming the first of these, in that order: `Close the %s to switch the interface.` with `%s` as vendor window, trade window, loot window, salvage window, keyboard layout window or house window. The switch happens by itself as soon as nothing holds it.
- **Switched back before it happened:** while it waits, turning the entry back clears the wait; nothing changes.
- **Stopped in the middle of a key swap** (the client quit): the next start finishes the swap from what was stored.
- **An always-on-screen game window that was already hidden** when AC++ came on is not shown when AC++ goes off.
- **Open AC++ windows** close when AC++ goes off; their places and sizes are kept for next time.

## Windows and pieces

- The whole screen and the default layouts: [screen](../../standards/windows/screen.md), [default layouts](../../layouts/defaults/).
- Replacing windows: [target window](../../standards/windows/target_window.md), [status bar](../../standards/windows/status_bar.md), [plugin bar](../../standards/windows/plugin_bar.md), [chat](../../standards/windows/chat.md), [compass](../../standards/windows/compass.md).
- Related pages: [Interface layout](interface_layout.md), [Hide UI](hide_ui.md), [Settings and keys](settings_and_keys.md).
