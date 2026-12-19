# Find Target

Find Target lists the named objects around the character and watches for names the player chooses. When a watched name comes into range it writes a chat line, can play a sound, marks the target on the Compass and can mark it in the world. A click on a listed object selects it and makes its place the destination. Player's view: [Find Target](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#find-target), [Nearby](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#nearby), [Watch List](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#watch-list), [Detected](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#detected), [Options](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#options).

## Rules

### The window

- The key command `Find Target` (Ctrl+F at first) and the `Find Target` gem on the Compass open and close it. Escape closes it. It opens on `Nearby` every time.
- Tabs: `Nearby`, `Detected`, `Watch List`, `Options`. Every option acts at once.
- With `Enable Find Target` off, the gem is drawn not available and the key does nothing.

### Which objects count

Both `Nearby` and the watch read the same set of objects, made from what the client knows:

1. Every object the player could select in the world: on the ground (not in a container, not wielded, not attached to another), with a position, not hidden from the interface, not a missile, particle effect or object that is not drawn. The character is left out.
2. In the character's area: the same landblock, or both the character and the object outdoors.
3. Within 240 m, measured in a straight line between the two positions, height included. Nearest first, at most 512.
4. `Nearby` also drops objects whose name is empty or only spaces.
5. Then `Detection Range` (5 to 240 m) cuts both lists.

Distances are shown as whole meters, rounded down: "38 m".

### Nearby

- Built about once a second, only while the window is open with `Nearby` in front, and at once when the tab is brought to the front with a build due. When the window closes the list and every first-seen time are dropped.
- **Kinds**, tested in this order:

| Test | Kind | Box |
|---|---|---|
| A player in the character's fellowship | fellow | `Players` |
| Any other player | player | `Players` |
| A corpse | corpse | `Other` |
| Portal item type, or the portal flag in its description | portal | `Other` |
| A lifestone | lifestone | `Other` |
| The vendor flag | vendor | `Other` |
| Creature item type, or an animated object that is fixed in place or shown on the radar (not a door, container, switch, corpse, lifestone or portal): attackable | monster | `Monsters` |
| The same, not attackable | NPC | `Other` |
| A door | door | `Other` |
| Icon 0x060012D3 or 0x06002356 (signs) | sign | `Other` |
| Anything else | other | `Other` |

- **Kind boxes** `Players`, `Monsters`, `Other` show or hide their kinds. At first only `Other` is checked.
- `Filter by Name` keeps the objects whose name holds the text (trimmed, without case). Boxes and filter apply before grouping.
- **Groups:** players go in `Players`; each fellow gets a row of its own, `Fellow:` and the name; then `Portals`, `NPCs`, `Vendors`, `Corpses`, `Lifestones`, `Signs`; monsters, doors and other objects group by name, without case. A group of one is a plain row. A group row reads "<group> (<count>)", shows its nearest member's distance and sits where its first member comes in the order; while open, its members follow it in the list's order. Groups start closed; which are open is forgotten when the window closes.
- `Expand All`: no groups, one row per object.
- A click on a group's triangle, or a double click on a group row, opens or closes it. Any other click on a group row selects its nearest member.

**Orders.** Ties go to the next key, then to the object's id.

| Order | Keys |
|---|---|
| `Sort by Default` | Kind: players and fellows, monsters, NPCs, vendors, portals, lifestones, corpses, signs, the rest; then distance; then name |
| `Sort by Distance` | Distance, then name |
| `Sort by Name` | Name without case, then distance |
| `Sort by Relevance` (chosen at first) | Score, highest first; then distance; then name |

**Relevance score**, the sum of:

| Part | Points |
|---|---|
| First seen 5 s ago or less / 15 s or less / 30 s or less | +1,000 / +600 / +250 |
| No other listed object has its name (without case), not a player: monster / anything else | +350 / +500 |
| Player or fellow | −200 |
| Otherwise, by name or kind: named exactly "Exploration Marker" / NPC or vendor / portal / corpse with a unique name / other corpse / anything else (monsters included) | +450 / +180 / +120 / −300 / −600 / +300 |
| Not a player, monster or corpse: name holds lever, switch, button, pedestal or altar | +900 |
| Not a player, monster or corpse: name holds key, gate, door, cache, crystal, orb, idol or fragment | +650 |
| Not a player, monster or corpse, seen more than 60 s: minus 2 a second past 60, at most | −500 |
| Name holds "'s Legendary", or the creature has an owner (a pet) | −2,500 |
| Nearness: 400 / (1 + meters / 20) | up to +400 |

First-seen time: when an object first appears in a build. Objects already there at the window's first build have no known time: they get no newness points and the full −500. An object missing from 3 builds in a row is forgotten; a change of its name or kind counts as a new object.

### Watch List

- Up to 128 names, each 1 to 256 characters after trimming spaces. Matching ignores case; no wildcards or patterns.
- `Exact Name` checked: the object's name must equal the text, and the row reads `Exact`. Otherwise the name must hold the text, and the row reads `Contains`. The box is off each time the window opens and is not saved.
- The same text with the same kind is refused; the same text may be in once as `Exact` and once as `Contains`.
- `Add Name` or Enter adds the field's text, on, at the end of the list, and empties the field. `Add Selected Target` adds the name of the object selected in the world, with the current `Exact Name`, and leaves the field. Each button is not available while its name would be refused (empty, a duplicate, or the list full).
- A row's own check box turns that name off without removing it; an off name is drawn dimmed. `Remove` removes the selected row; it is not available with none selected.
- The list keeps the order the names were added in.

### Detection

1. While `Watch for Targets` is on, the client looks at most twice a second (every 0.5 s), whether the window is open or not and whether the Compass shows or not.
2. A target is an object of the set, not dying, within `Detection Range`, whose name matches a watched name that is on.
3. `Detected` lists every target, nearest first, with its distance. `Filter by Name` narrows it as on `Nearby`. The rows are made again when the targets or their order change; the distances follow each look.
4. A target is **new** when its id was not detected in the last 30 seconds, or its name or class changed. Every detection renews its 30 seconds; out of range, filtered out by the list or with the watch off, the time runs out.
5. After a login, a character change, or `Enable Find Target` turned back on, every target is new again and a look runs at once.

### Alerts, for the new targets of one look

- **Chat line**, with `Chat Alert` on: one line for all of them, nearest first: `Target Detected:` then "Name (38 m)" for at most three, joined by ", ", then ", +2 More" for the rest. Green #79D279. It is written only on the client, never sent to the server, and shows only in the chosen chat window, whatever that window's filters say. If the chosen chat window is closed, it goes to the main chat window.
- Lines wait in a queue and go out at most one a second. At most 8 wait; a ninth drops the oldest. Turning the watch or the chat alert off empties the queue.
- **Sound**, with `Sound Alert` on: the chosen sound once, at `Alert Volume` times the game's effects volume and master volume. It plays on every look that finds a new target, so at most twice a second; it is not queued.
- **Compass:** a red x on each of the nearest 16 targets, on its mark when the mark is drawn inside the disc, else at its place, held just inside the edge when outside the view. See [Compass and Remote Arrow](compass.md).
- **World marks**, with `Mark Targets in the World` on: over each of the nearest 16 targets, a green diamond 0.28 m wide and 0.32 m high, always facing the camera, 0.35 m above the top of the creature's body (taken as at least 0.30 m high), or 2.2 m above the object's position when its model is not known. Updated ten times a second.

### Clicks on rows

- A left click on a `Nearby` or `Detected` row selects that object in the world and sets the place where it is now as the destination, under its name. The destination does not follow the object. There is no right-click menu.
- The object stays selected past the distance where others are dropped. See [Far selections](target_window.md#far-selections).

## What it needs from the client

- The list of objects the client knows, each with its id, name, class, position, icon, item type, description flags, owner, and whether it is a player, corpse, door, lifestone, vendor, attackable, dying, in a container, wielded or hidden.
- The character's position and id; the fellowship's members.
- Selecting an object in the world; the shared destination ([Map and Atlas pages](map_and_atlas.md)).
- Writing a local line into one chosen chat window ([Chat windows and filters](chat.md)); knowing which chat windows are open.
- Playing a short PCM sound at a volume; a file dialog that does not stop the game while it is open.
- Drawing simple shapes in the 3D world, facing the camera.

## Options and saved state

| Option | Default | Range |
|---|---|---|
| `Watch for Targets` | On | |
| `Mark Targets in the World` | Off | |
| `Detection Range` | 240 m | 5 to 240 m, steps of 5 |
| `Chat Alert` | On, `Main Chat` | `Main Chat`, `Chat Window 1` to `Chat Window 4` |
| `Sound Alert` | Off | |
| Sound | `Default Chime` | A chosen file |
| `Alert Volume` | 70% | 0 to 100%, steps of 5 |
| `Nearby` order, `Expand All`, kind boxes | `Sort by Relevance`, off, only `Other` | |

- `Choose Sound...` opens a file dialog for WAV files. The file must be a whole PCM 16-bit WAV, mono or stereo, 8 to 48 kHz, up to 10 seconds and 1 MiB. The client keeps its own copy, so the original may move or go. A refused file or a cancel changes nothing. The button is not available while the dialog is open. The sound's name shows at the right of `Sound Alert`.
- `Use Default` goes back to `Default Chime`; not available while it is in use. `Test` plays the sound at `Alert Volume`, also with `Sound Alert` off.
- **Per character:** the watch list (names, kinds, on or off, in order) and every option above. The list starts empty.
- **Per computer:** `Enable Find Target` (Settings, Game Play; on at first) and the window's place.
- Not kept: the filters, the `Name` field, `Exact Name`, which groups are open, the tab.

The default chime is a sound this client ships; another client uses any short chime of its own.

## Edge cases

- `Enable Find Target` off: the window closes, and the watch, the queued chat lines, the Compass's red x and the world marks stop at once.
- `Watch for Targets` off: `Detected` empties at once and no alert comes.
- Logged out, or AC++ off: the targets and the marks are dropped.
- While the interface is hidden by Hide UI the world marks are hidden and the key does nothing; the watch and chat lines go on.
- A target that starts dying leaves the list at the next look.
- A sound file that can no longer be read plays nothing; the alert is otherwise the same.
- A click on a row whose object the client no longer knows sets no destination.
- Changing `Detection Range` acts at the next look, within half a second.

## Windows and pieces

- Window page: [Find Target](../../standards/windows/find_target.md); layout data: [layouts/windows/find_target/](../../layouts/windows/find_target/).
- The red x on the Compass: [Compass](../../standards/windows/compass.md).
- Pieces special to it: the group triangle on `Nearby` rows and the world diamond are drawn, not pieces.
