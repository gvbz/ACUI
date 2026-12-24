# Settings and keys

The `Settings` section of the main menu window holds the client's options on five pages: `Game Play`, `Character`, `Chat`, `Config` and `Keybinds`. Every option takes effect at once, with no Apply button. AC++ adds its own interface options to `Game Play` and has its own key set, edited on `Keybinds`, with its own defaults. Player's view: [Settings](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#settings), [Pages](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#pages), [User Interface Options](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#user-interface-options), [Keybinds](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#keybinds), [Default keys](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#default-keys).

## Rules

### Pages

| Page | Holds | Saved |
|---|---|---|
| `Game Play` | `Leave World`, `Quit`, `Help`, `Plugin Manager`, `Reset Graphics` (the game's own steps); `Keybinds`, after `Help`, opens the `Keybinds` page; `User Interface Options` and `Shortcut Menu Options` | Per computer |
| `Character` | The game's character options | By the server, per character; each check box sends its one option at the click, only when it changes it |
| `Chat` | Channels per chat window, chat filters, chat opacity | Per computer |
| `Config` | Sound, camera, graphics, rendering, input, screenshots | Per computer |
| `Keybinds` | The AC++ key set | Per computer |

- **Opening:** the Settings gem on the target window opens the page the section last showed (`Game Play` the first time); Settings: Config (O) opens `Config`; Escape with nothing left to close opens `Game Play`, and its `Keybinds` button the `Keybinds` page, so the keys can always be reached. The game's own options panel is never shown while AC++ is on.
- **Sliders** follow the drag. `Interface Scale` applies when the handle is let go or an arrow key moves it; the opacity sliders apply during the drag and are saved on release.
- **Writing:** changes on `Character`, `Chat`, `Config` and `Keybinds` are written to the settings store once, 1 s after the last change, and at once when a Settings window closes, at a logout and when the client quits. The interface options on `Game Play` are written when set (a slider on release).
- **`Defaults`** on `Character`, `Chat`, `Config` and `Keybinds` asks `Set every option on this page to its default?` with `Defaults` and `Cancel`, then sets each option of that page that differs from its default. `Game Play` has none. `Chat`'s `Defaults` also sets `Chat Font` to Arial and `Chat Font Size` to the default layout's size.

### User Interface Options

On `Game Play`, in this order. Each acts at once and is kept per computer.

| Option | Default | Range | Does |
|---|---|---|---|
| `Chat Font` | Arial | `Arial`, `Courier New`, `Palatino Linotype`, `Tahoma`, `Times New Roman` | Font of every chat window |
| `Chat Font Size` | By layout | `Tiny`, `Small`, `Medium`, `Large`, `Extra Large` | Chat text size |
| `Lua Plugin Text Scale` | 100% | 75% to 200%, steps of 25% | Text size of the client's Lua plugins |
| `Interface Scale` | By layout | 80% to 120%, steps of 1% | Size of the whole AC++ interface |
| `Background Color` | `Oxblood` | `Umber` #19140E, `Grey` #151517, a blue #0F141B (the third in the list), `Oxblood` #1A0F0E, `Moss` #101610, `Violet Dusk` #15111B | Ground under the stone of the main menu window, question windows, pack windows, Shortcut Menu and Auxiliary Menu |
| `Main Window Opacity` | 100% | 20% to 100% | Ground of the main menu window only |
| `Pack Window Opacity` | 75% | 20% to 100% | Ground of the pack windows only |
| `Snap Windows` | On | On, off | [Snapping](interface_layout.md#snapping) |
| `Health Bars Above Mobs` | On | On, off | [Scrolling Combat Text and health bars](scrolling_combat_text.md) |
| `Scrolling Combat Text` | On | On, off | [Scrolling Combat Text and health bars](scrolling_combat_text.md) |
| `Hover Descriptions` | On | On, off | [Hover Descriptions](hover_descriptions.md) |
| `Rotate Compass with Character` | Off | On, off | Compass turns with the character; off, north stays up |
| `Compass Impassable Terrain` | On | On, off | Red shading on ground too steep to walk, on the Compass |
| `Compass Contour Lines` | On | On, off | Height lines on the Compass |
| `Map Impassable Terrain` | Off | On, off | The same shading on the Map page |
| `Map Contour Lines` | On | On, off | The same lines on the Map page |
| `Self Hosted Wiki Page` | On | On, off | [Wiki window](wiki_window.md); the address field under it is unavailable while it is off |
| `Enable Autopack` | On | On, off | Off turns the feature off completely |
| `Enable Global Inventory` | On | On, off | The same |
| `Enable Find Target` | On | On, off | The same |

- "By layout": the default layout chosen at the first start gives it ([Interface layout](interface_layout.md#default-layouts)).
- Opacity changes only the ground; frames, lines, text, icons and slots stay solid.
- The wiki address is taken when the field is left or Enter is pressed.
- `Shortcut Menu Options` follow on the same page: [Shortcut Menu](shortcut_menu.md).

### Keybinds

- **Groups,** at the left: `Main Menu`, `Movement`, `Camera`, `Combat`, `UI`, `Emotes`, `Shortcut Menu`. `Main Menu` has one command per page tab of the main menu window (except the Keybinds page) and `Backpack`; a key opens the window on that page; a second press while that window is in front closes it, and while it is behind brings it to the front.
- **Columns:** `Key 1`, `Key 2`, `Gamepad`. A command's third key (the game's third column, not shown) is kept until `Key 1` or `Key 2` of that command changes.
- **Binding:** a click on a key cell shows `Press a Key` and takes the next key. The key is taken when the last key is let go, with the modifiers that were held when it was pressed. A modifier alone, a mouse button and the mouse wheel (up or down) count as keys. The `Gamepad` column takes gamepad buttons and stick directions, with gamepad buttons held before as modifiers.
- **Held keys:** a keyboard key held while another is pressed is a held key, as C held with 1. Modifiers and held keys together: at most two before the last key.
- **Escape** ends the wait with no change. **Backspace** alone clears the cell.
- **One chord, one command per context.** Contexts are: general, melee, missile, magic, Auxiliary Menu shortcuts and the alternate camera. If another command in the same context has the chord, a question asks "<key> is used by <command>. Use it for <command> instead?"; `Yes` moves the chord, `No` leaves both. A held key that is itself another command's key is asked about the same way.
- **In effect at once:** each change is saved as the AC++ set and made the active keys.
- **While the page is shown,** game keys do nothing and clicks in the world are ignored.
- **Quick-show always has a key.** `Quick-Show Pinned Windows (Hold)` shows the pinned windows, so it is never left without one. When it has no key in `Key 1` or `Key 2`, nor a kept third one (its last key cleared, a loaded set or an imported game keymap without one), `Key 1` becomes Left Control, taken back from another command of its context or from the keys marked to do nothing. A mark to do nothing on one of its own keys is removed, whichever group of keys it is in; marks on a key with a modifier, as Ctrl+1, stay. The player may move the command to another key. The game's own set is not touched.
- **`Defaults`** puts back the AC++ default set below. **`Save As...`** writes the set to a named file (asking before it overwrites one); **`Load File...`** lists the files in a drop-down and loads one at once. A file that is not an AC++ key file (the game's own key files included) is refused, with a line in the chat log saying why.
- When a whole set is applied (switching AC++ on, `Defaults`, `Load File...`), an Auxiliary Menu shortcut key that a Shortcut Menu slot also has is cleared from the shortcut.
- The AC++ set never changes the game's own set. AC++ removes some of the game's commands from its set: the spell bar commands, the game's panel keys it replaces, World Panel, and the client's own Show / Hide Interface (its Alt+Z is blocked and does nothing).

- **`Use Closest Unopened Corpse` and `Use Next Unopened Corpse`,** in the group `UI`, select a corpse within 75 m (25 m indoors) that has not been opened yet, and use it. The closest one is the nearest to the character. The next one is the next farther than the selected object; after the farthest comes the nearest, and with nothing selected the farthest comes first. With every corpse opened, a corpse still selected is used again.

### Default keys

The AC++ default set. Every command not listed has no key, and no gamepad button is set.

| Group | Command | Key |
|---|---|---|
| `Main Menu` | `Backpack`; Community: Fellowship; Spells: Spellbook; Character: Skills; World: Map; Settings: Config | B; L; J; K; M; O |
| `Movement` | Move Forward; Move Backward | W, Up; S, Down |
| | Strafe Left; Strafe Right | A; D |
| | Turn Left; Turn Right | Left; Right |
| | Run / Walk Modifier; Jump; Autorun | Left Shift; Space; middle mouse button |
| `Camera` | Zoom Camera In; Zoom Camera Out | Num -, wheel up; Num +, wheel down |
| | Rotate Camera Left, Right, Up, Down | Num 4, Num 6, Num 8, Num 2 |
| | Alternate Camera: Rotate Left, Right, Up, Down | Left, Right, Up, Down (while the alternate camera is held) |
| | Reset Camera; First Person Camera; Overhead Camera; Bird's-Eye Camera; Hold Alternate Camera | Num 0; Num .; Num 5; Num Enter; Num / |
| | Toggle Classic Rendering; Show / Hide 3D World | Alt+V; Alt+H |
| `Combat` | Combat Mode | Tilde (the key left of 1) |
| | Closest Monster; Next Monster; Last Attacker | Tab; semicolon; Home |
| | Melee: and Missile: High Attack, Medium Attack, Low Attack | Page Down, End, Delete |
| | Melee: Increase Power, Decrease Power; Missile: Increase Accuracy, Decrease Accuracy | Page Up, Insert |
| `UI` | Use Selected Object; Pick Up Selected Object; Examine Selected Object | R; F; Ctrl+E |
| | Begin Chat; Quick-Show Pinned Windows (Hold); Dismiss Window / Options | Enter; Left Ctrl; Escape |
| | Closest Player; Previous Player; Next Player; Closest Radar Object | Slash; comma; period; Backspace |
| | Previous Nearby Item; Next Nearby Item | Left bracket; right bracket |
| | `Compass`; `Find Target`; `Hide UI` | N; Ctrl+F; Alt+X |
| | `Plugin Manager`; Capture Screenshot; Log Out | Ctrl+Shift+F1; Num *; Shift+Escape |
| `Emotes` | Wave; Laugh; Cheer | H; Y; U |
| `Shortcut Menu` | Row 1, Slot 1 to Row 1, Slot 12 (the bottom row) | 1 to 9, 0, -, = |
| | Row 2; Row 3; Row 4, the same 12 slots | The same keys with C held; with V held; with Alt |
| | `Next Page`; `Previous Page` | Mouse button 5; mouse button 4 (the thumb buttons) |
| | `Shortcut 1` to `Shortcut 8`; Shortcut 9 to Shortcut 16 | F1 to F8; F1 to F8 with C held |

No default key: `Toggle Shortcut Menu`, `Wiki Window`, `Autopack`, `Global Inventory`, `Use Closest Unopened Corpse`, `Use Next Unopened Corpse`, Chat Window 1 to Chat Window 4, the other main menu page commands, and the rest of the game's commands.

## What it needs from the client

- The client's options with their stored values, and its character options as the server keeps them, with a way to send one option.
- Key events, mouse buttons, the wheel and gamepad input before the game handles them, and a key system where each command holds two keys plus a gamepad button, with contexts and blocked chords.
- A per-computer settings store with delayed writing, and a question window.
- `Lua Plugin Text Scale` and `Plugin Manager` are for this client's Lua plugins; another client would use its own add-on system or leave them out.

## Options and saved state

- Every option above is kept per computer; `Character` options are kept by the server per character.
- The AC++ key set and the game's own key set are both kept per computer; turning AC++ off makes the game's set active again ([Turning AC++ on and off](turning_on_and_off.md)).
- Key files are kept per computer in a folder of their own, in a form of their own (not the game's).

## Edge cases

- **AC++ switched while the Keybinds page is open:** the switch waits until the page closes ([Turning AC++ on and off](turning_on_and_off.md#edge-cases)).
- **A key chord taken in another context** (melee and missile) is no conflict: the same key can act in each.
- **A fourth key in a combination** is not taken.
- **Load File... with no files:** a question says there are none yet and where `Save As...` writes them.
- **Save As... with no name:** not saved; a line in the chat log says to enter a file name.
- **A slider dragged while its page closes:** the value shown is saved.

## Windows and pieces

- [settings](../../standards/windows/settings.md), layout data in [layouts/windows/settings](../../layouts/windows/settings/).
- [main_menu_window](../../standards/windows/main_menu_window.md), [question](../../standards/windows/question.md).
- Related: [Main menu window](main_menu_window.md), [Hide UI](hide_ui.md), [Shortcut Menu](shortcut_menu.md).
