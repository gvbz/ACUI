# Main menu window

One window holds every game panel: seven sections along the top, the pages of a section under them, and the page. Several can be open at once, so the player can keep the Backpack beside the Spellbook or the Map. This page covers the window itself and three of its sections: Community, Character and Quests. Player's view: [Main menu window](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#main-menu-window), [Community](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#community), [Character](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#character), [Quests](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#quests).

## Rules

### Sections and pages

| Section | Pages, in tab order | First page |
|---|---|---|
| `Backpack` | none | the section itself |
| `Community` | `Allegiance`, `Fellowship`, `Friends`, `Squelch` | `Fellowship` |
| `Spells` | `Spellbook`, `Components` | `Spellbook` |
| `Character` | `Attributes`, `Skills`, `Titles`, `Information`, `Cantrips`, `Luminance` | `Skills` |
| `Quests` | `Contracts`, `Journal`, `Books` | `Contracts` |
| `World` | `Map`, `Atlas`, `House` | `Map` |
| `Settings` | `Game Play`, `Character`, `Chat`, `Config`, `Keybinds` | `Game Play` |

### Opening and closing

1. No main menu window is open after logging in.
2. **One place per page.** No two windows ever show the same section and page. Any action that would make a window show what another open window shows brings that other window to the front instead and changes nothing else.
3. **Tabs.** A click on a section tab shows that section on the page this window last showed there (its first page, from the table above, the first time). A click on a page tab shows that page. A click on the selected tab does nothing, with or without Shift.
4. **Shift and click** on a tab that is not selected opens another window, 24 right and 24 down from the window clicked, kept on screen: a page tab on that page, a section tab on the section's first page.
5. **Keys.** `Backpack` and every page but `Keybinds` have a command in the keybind group `Main Menu`, named after the section and the page (for example Community: Fellowship). Default keys: B for `Backpack`, L for `Fellowship`, J for `Spellbook`, K for `Skills`, M for `Map`, O for `Config`; the others have none.
6. The keys act on one window, the keys' window: the window the keys opened. When it is closed, the front window that no target window gem opened becomes the keys' window. A key for page P:
   - the keys' window shows P and is the front window: it closes;
   - the keys' window shows P behind another window: it comes to the front;
   - another window shows P: that window comes to the front;
   - there is no keys' window: a new one opens on P at its saved place;
   - otherwise the keys' window changes to P and comes to the front.
7. **Target window gems** (`Community`, `Spells`, `Character`, `World`, `Settings`; `Quests` has none). A gem is lit while any open window shows its section. A press on a lit gem closes the window it opened, or, if that window no longer shows the section, the front window that does. A press on an unlit gem opens a new window on the page that section last showed in any window since login (its first page before that), 24 right and down from the front main menu window (at its saved place when none is open), and that window becomes the gem's. The keys never change a gem's window.
8. Whatever opens one of the game's own panels (inventory, character, spellbook, quests, social, options, world, by their keys or the toolbar's buttons) opens the matching section instead. Using a side pack opens `Backpack` and opens and scrolls to that pack's block.
9. **Pin** hides the frame, both tab rows, `Pin` and `Close` and keeps their room, so the page does not move. Holding the key command Quick-Show Pinned Windows (Hold) (Left Control by default) shows them again.
10. **Escape** first closes the front small pop-up (a menu, a list, a field being edited, a selection in a slot area). With none open, it closes the window that was opened most recently and is not pinned; main menu windows count as any other window. A pinned window is never closed by Escape.
11. A window is moved by the top line of its frame and the empty part of the section row. It is not resized, except for the sized pages listed on the [window page](../../standards/windows/main_menu_window.md#sized-pages).

### Pages follow the game

Each open page of Community, Character and Quests reads the game state every 0.2 seconds while it is shown and redraws what changed. There is no refresh button. Selections (a vassal, a fellow, a friend, a squelch entry, a title, a contract) are kept per window and forgotten when the window closes.

### Community

- **Allegiance.** While an `Allegiance` page is shown in any window, the client asks the server for allegiance updates; when none is shown, it asks it to stop. `Fellowship` does the same with fellowship updates.
- `Swear` is available when the character has no patron and the object selected in the world is a player who is not the character, the monarch, or one of the character's vassals. It asks first with the game's own swear text, title `Swear Allegiance`, buttons `No` and `Yes`, then sends the swear to that player.
- `Break` is available when the character has a patron. It asks "Break allegiance with <patron>?" (title `Break Allegiance`, buttons `Cancel` and `Break`), then sends the break for the patron.
- `Kick` is available when a vassal is selected. It asks with the game's own kick text (title `Kick Vassal`, `No` and `Yes`), then sends a break for that vassal.
- **Fellowship.** `Create Fellowship` needs a name; it sends the name, trimmed and cut to 32 characters, with the character's share-experience option. Enter in `Fellowship Name` creates.
- `Leader` and `Dismiss`: the character leads and another fellow is selected. `Open` and `Disband`: the character leads; `Open` reads `Close` while the fellowship is open and toggles it. `Recruit`: in a fellowship, the character leads or it is open, fewer than 9 fellows, and the object selected in the world is a player who is not the character and not a fellow. `Quit` by the leader first hands the lead to the first other fellow in the list. `Quit` and `Disband` do not ask.
- Each fellow shows level and experience share. With an even split, the share by number of fellows is 100, 75, 60, 55, 50, 45, 40, 35 and 31 percent for 1 to 9 fellows. Otherwise each fellow's share is the cost of their next level over the sum of all fellows' costs, rounded down. With sharing off the share is 0. When a level's cost is not known, the share shows as two dashes.
- The check boxes (`Ignore Allegiance Requests`, the four fellowship options, `Appear Offline`) are character options kept by the server: a click sends the option, and the box follows what the server reports.
- **Friends** are sorted online first, then by name ignoring case. `Send Tell` needs an online friend selected: it opens the chat input with /tell, the name and a comma. `Remove` asks "Remove <name> from your friends?" (title `Remove Friend`, `Cancel` and `Remove`). `Add` needs a name and fewer than 50 friends; Enter adds; the field clears after sending.
- **Squelch** entries are sorted by name. `Squelch Character` and `Squelch Account` need a name and fewer than 50 entries; Enter squelches the character; the field clears after sending. `Remove` sends the unsquelch at once, with no question.

### Character

- The first row of `Attributes` and `Skills` is selected when the page opens.
- `+10` raises the selected row by 10 points, or by what is left to its maximum; the single arrow by 1. Each click sends the whole experience cost at once, from the unassigned experience the client has at that moment, with no wait for the server, so quick clicks each send. An arrow is not available when the experience does not cover the whole cost, the row is at its maximum, or the cost table is not loaded. Nothing is ever raised in part.
- Skill groups, in order: `Specialized Skills`, `Trained Skills`, `Untrained Skills`, `Unusable Skills`; an empty group is left out. An untrained skill (or one that needs training) has one arrow that trains it when the skill credits cover its cost. It asks "Train <skill> for <n> Skill Credits?" (Credit when the cost is 1; title `Train Skill`, `Cancel` and `Train`).
- `Set as Display Title`, or a double click on a title, sends the new display title. It is not available for the current title.
- A training or a title change waits for the server: until the value changes, at most 3 seconds, the same action is not available again.
- `Information` is read only. `Cantrips` lists every cantrip from worn items and active enchantments by group, with its level, "(2)" when two items give it, a dash when none does, and the item it comes from. `Luminance` shows the luminance spent and each seer's auras; a count is green when full, yellow when partly done, grey at 0.

### Quests

- **Contracts** come from the server's contract list, with names, descriptions and places from the game files. They are sorted by name at first. A click on the `Contract` or `Status` head sorts by that column; a second click on the same head reverses it. Status order: the status text (a contract waiting to repeat counts as `Done`, then by the time left), then the name ignoring case, then the contract number.
- Status text: `Available`, `In Progress`, `Done`, "Done (<time> to Repeat)", or the game's progress text with the count filled in. Timing: `Time left: ` with a countdown, `Available in: ` with a countdown, or `Not Timed`.
- `Contact Location` and `Quest Area` are links when the contract has that place: a click sets the destination there and centers the Map page on it, without opening it. See [Compass and Remote Arrow](compass.md).
- `Abandon` asks "Abandon <contract>?" (title `Abandon Contract`, `Cancel` and `Abandon`), then sends the abandon.
- **Journal** pages hold `Title` (at most 32 characters), `Label` (16), `Location` (16) and `Notes` (2,048). Every change is saved as typed. `New` adds an empty page at the end. `Delete` asks "Delete <title>?", or "Delete Page <n>?" for a page with no title; an emptied journal gets one blank page. The two gems move the selected page up or down and are not available at the ends. `Search` keeps the pages whose title, label or notes contain the text, ignoring case; `Reset` clears it. `Record` writes the character's position as, for example, 12.3N 45.6E (one decimal).
- **Books** lists the carried books and notes, main pack first, then each side pack in column order, then a book open in the world that is not carried. Using a book shows it on a Books page. A carried book the character may write shows a text area, `New Page` and `Delete Page` (which asks "Delete Page <n>?"); any other book is read only. Typing stops at the page's limit, and the page is sent when the text area loses the keyboard. `Author` shows `Unknown` when the page names none.

## What it needs from the client

- A key binding system with user commands, and the target window's section gems.
- The game's own panels' open requests (inventory, character, spellbook, quests, social, options, world) so they can open the sections instead.
- Allegiance: the server's allegiance data (name, rank, monarch, patron, vassals with experience passed up), the update request message, swear and break messages, and the game's string table for the swear and kick questions.
- Fellowship: the fellowship data with each fellow's level and vitals, the even-split flag, create, quit, disband, dismiss, recruit, new leader and openness messages; the experience table for level costs.
- Friends and squelch lists with online state; add and remove friend, squelch and unsquelch messages; setting a single character option.
- The character's attributes, vitals and skills with their experience spent, ranks and training; unassigned experience and skill credits; the experience tables; raise, train and set-title messages; titles with their names; worn items' spells and active enchantments; the luminance properties.
- The contract list with stages and timers, the contract table from the game files, the abandon message; a map destination (see [Map and Atlas pages](map_and_atlas.md)).
- Book contents by page, the book data request, page edit, add and delete messages, and the server's open-book event.

## Options and saved state

- Per computer: each main menu window's place and pin, by window number (a new window takes the lowest free number), and the size of each sized page.
- Per session only: each window's page in each section, and the page each section showed last (for the gems).
- The Community check boxes are character options kept by the server.
- The journal is saved per server and character on the computer. This client shares that file with its own journal panel; another client keeps it in a local file of its own.
- `Main Window Opacity` fades the ground and the tab faces (see the [window page](../../standards/windows/main_menu_window.md)).

## Edge cases

- A key for a page another window shows only brings that window forward; it never moves the keys' window.
- Closing the keys' window makes the next key use the front window that no gem opened, or open a new one.
- A gem pressed while no main menu window is open opens its window at the saved place.
- Buttons that cannot act are drawn not available; a click on one sends nothing.
- A button's rule is checked again at the click against the latest read: a world selection or a fellow that changed in between makes the click send nothing.
- Quick clicks on a raise arrow each send, each worked out from the unassigned experience the client has at that click; the page shows the server's values at its next read.

## Windows and pieces

- Window pages: [main menu window](../../standards/windows/main_menu_window.md), [community](../../standards/windows/community.md), [character](../../standards/windows/character.md), [quests](../../standards/windows/quests.md).
- Layout data: [main_menu_window](../../layouts/windows/main_menu_window/), [community](../../layouts/windows/community/), [character](../../layouts/windows/character/), [quests](../../layouts/windows/quests/).
- Pieces special to the window: `tab_section_selected`, `tab_selected`, `tab_line`, `winbtn_pin`, `winbtn_pin_on`, `winbtn_close`. Question windows: [question](../../standards/windows/question.md).
