# Hide UI

One key command hides everything drawn over the game world, for clean screenshots and video, and the same command shows it all again exactly as it was. Nothing is closed or changed while hidden: the character can still move, fight and use the Shortcut Menu, and automation keeps running. Player's view: [Moving and arranging windows](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#moving-and-arranging-windows), [Default keys](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#default-keys).

## Rules

### The command

- `Hide UI`, in the `UI` group of the Keybinds page, after `Find Target`. Default key in the AC++ key set: Alt+X. No key in the game's own key set.
- A press hides; the next press shows. It does nothing while AC++ is off.
- It is the only hide command of AC++. The client's own Show / Hide Interface command is removed from the AC++ key set, and its old key Alt+Z is blocked there (it does nothing) unless the player puts it on another command.
- Hide UI uses the client's own hidden state, so a change of that state made any other way gets the same handling below.
- This client also hides the interface by itself while its 3D world is hidden (Show / Hide 3D World, Alt+H) and the game is in the background or minimized. The interface comes back when the player returns to the game, or stays hidden if `Hide UI` had hidden it.

### What is hidden

Hidden:

- Every AC++ window and standing piece, the target window, notices, the tooltip under the pointer, health bars above monsters, scrolling combat text, Find Target's marks and a dragged item's picture.
- What the client's own hide command hides: the game's own interface layer, the client's plugin windows and what plugins draw in the world, the client's hover tooltip and its frame-rate counter.
- The client's `Plugin Manager` panel, if it was open.

Still working:

- Movement, combat, targeting and camera keys; use, pick up, emotes and screenshots; clicks on the world.
- The Shortcut Menu's slot keys and its `Next Page` and `Previous Page` keys; the Auxiliary Menu's keys (`Shortcut 1` to `Shortcut 16`).
- Shortcut Menu macros and functions, Auto Buff and the other automation.

Hidden parts are neither drawn nor hit by the pointer: a click where a window was goes to the world.

### When it hides, in the same frame

Everything that Escape would end is ended:

1. Drags: an item or spell being dragged is cancelled, a window or piece being moved or sized stops where it is, every held press on an AC++ part is let go.
2. A pending use (an item waiting for its target) is cancelled.
3. Open menus and list boxes close.
4. The keyboard leaves any AC++ text field and goes back to the game. The field and its text stay: a split or amount box, a pack being renamed and an inscription come back as they were.
5. The `Plugin Manager` panel, if shown, is hidden, and shown again when the interface shows.

### Keys that do nothing while hidden

These keys are eaten before the game or AC++ sees them, so they neither act nor open anything:

- Escape, Begin Chat (Enter), Toggle Chat Entry, Examine Selected Object.
- The game's panel and window keys: inventory, spellbook, skills, attributes, spell components, contract journal, world, allegiance, fellowship, beneficial and harmful spells, vitae, link status, options, configuration options, friends, house, journal, quest management, journal page list, keyboard settings, and chat windows 1 to 4.
- The AC++ window keys: `Backpack`, `Compass`, `Wiki Window`, `Find Target`, `Autopack`, `Global Inventory`, every main menu page command (Settings: Config and the others) and `Toggle Shortcut Menu`.

`Hide UI` itself, the Shortcut Menu's slot and page keys and the Auxiliary Menu's keys are never eaten, even when they share a chord with one of the keys above. Any other key acts as usual.

### How it ends

- A press of `Hide UI` shows everything again, in the same places and states.
- It is also shown at every login and every time AC++ is turned on or off. The hidden state is not saved.

## What it needs from the client

- A single hidden state for the whole interface, which hides the game's own interface and stops it taking presses; AC++ windows read it every frame. This client has one for its own hide command; another client needs the same switch over its interface and plugins.
- Key events before the game's key handling, with the commands each chord matches, so chosen commands can be eaten.
- The list of open menus, list boxes and text fields, and the drags in progress, to end them.

## Options and saved state

| Option | Default | Range |
|---|---|---|
| `Hide UI` key (Keybinds, `UI`) | Alt+X | Any key or chord |

Nothing is saved: the interface is always shown after a login.

## Edge cases

- **Notices while hidden** are dropped. They are not shown later.
- **A question window open while hidden** stays open but hidden and takes no click; it waits for its answer until the interface is shown again.
- Nothing opens from the eaten keys.
- **Hidden during a drag of a window** (the Quick-show key held): the window stays where it was dragged to.
- **AC++ turned off while hidden:** the interface is shown again as part of the switch.
- **Pressed while AC++ is off:** nothing; the client's own hide command, if bound, works as before.

## Windows and pieces

- Hides every window: see [screen](../../standards/windows/screen.md) for the standing pieces.
- Keys: [Settings and keys](settings_and_keys.md), [settings window](../../standards/windows/settings.md).
- Related: [Interface layout](interface_layout.md), [Turning AC++ on and off](turning_on_and_off.md).
