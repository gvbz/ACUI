# Quests

![Quests section, Contracts page: the contract list at the left with a selected and a hovered row, the selected contract's details and Abandon at the right](../images/contracts.png)

Three pages of the main menu window: the character's contracts, a journal of the player's own notes, and the books and notes the character carries. Frame and tabs: [main_menu_window.md](main_menu_window.md).

## Layout

Each page has the section's content area: 840 by 582 (the page body less 16 on every side). Field labels are lines of 21 with 6 under them; fields and buttons are 32 high. See [Page layout](../05_controls.md#page-layout).

### Contracts

| Part | Size and place |
|---|---|
| Table | 496 by 582 at the top left; head and rows 29 high; `Status` column 191 wide at the right; ground `#070708`, hovered row `#261E13`, selected row `#41321A` |
| Details column | 320 wide at the right, 24 from the table; the `Contract` row at 18, the name bold in `#F6EAB3`, right-aligned in a column of 210; a long name wraps and moves the rows under it down |
| Value rows | `Status`, `Contact`, `Contact Location`, `Quest Area`, `Timing`, 28 each, from 46 |
| Description | 13.5 under the rows, 12 in, wrapped at 296, cut at the page's foot; `Abandon` at the right edge, 22.5 under it |

`Status` is `#79D279` for `In Progress`, `#A8A49A` for `Available` and `Done`. `Contact` and `Timing` are `#FFFF00`. `Contact Location` and `Quest Area` are coordinate links. In the table a long name is cut.

### Journal

| Part | Size and place |
|---|---|
| Left column | 300 wide at 16: `Search` with its field (196) and `Reset` |
| `Pages` table | 300 by 425 under its label; columns `#` (about 41), `Title`, `Label` (about 90); rows 29 |
| Bottom row, left | on the bottom line: `New`, `Delete` 8 apart, then two small gems (28) at 252 and 288 |
| Right column | from 340 to the right edge (516): `Title` field (324) and `Label` field (180) |
| `Notes` | text area 516 by 425, padding 12 by 10 |
| Bottom row, right | `Location` field (412), `Record` at the right edge |

![Journal page: the Pages table with a selected and a hovered row, the selected page's fields at the right](../images/journal.png)

### Books

| Part | Size and place |
|---|---|
| Book slot | 40 by 40 at 16: a dark bevel of 2, a ring of black at 60%, the item's icon inside; the `Book` drop-down at 70, 358 wide |
| `Page` drop-down | 200 wide, 14 right of `Book`; options such as `Page 1 of 1` |
| `Author` row | 200 by 28 at the right edge, its foot level with the drop-downs; the label at the left, the name bold at the right, 8 in |
| Reading box | 840 wide, from 46 under the drop-downs' top to the bottom line (509); text 16 on a 26 line, 18 in and 14 down |
| Writable book | a text area of the same width, 463 high, and `New Page`, `Delete Page` on the bottom line |

![Books page reading a note, with Author Unknown](../images/quests_books.png)

## Pieces

| Family | Used for |
|---|---|
| `list_box` | Contracts table, `Pages` table, reading box |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Scrollbars, shown only when there is something to scroll |
| `button_red` | `Abandon`, `New`, `Delete`, `New Page`, `Delete Page` |
| `button_red_low` | `Reset`, `Record` |
| `input` | Journal fields, `Notes`, the writable book's text area |
| `gem_sm`, `sym_move_page_up_sm`, `sym_move_page_down_sm` | Move the journal page up or down |
| `drop_green`, `drop_green_list`, `drop_green_row` | `Book` and `Page` drop-downs |
| `tooltip` | Whole author name when it is cut |

## Behavior

- Opens from the `Quests` section tab. There is no target window gem and no default key; each page has a command in the keybind group `Main Menu`.
- Contracts: the first contract is selected when the page opens. Click `Contract` or `Status` to sort; click it again to reverse. A coordinate link sets the destination and centers the [Map page](world.md) on it, without opening it. `Abandon` asks first in a [question window](../07_windows.md#question-windows) (`Abandon Contract`).
- Journal: saved as typed, per character and server, on the player's computer. `New` adds a page; `Delete` asks first. The gems move the selected page and are disabled at the ends of the list. `Search` filters by title, label and notes; `Reset` clears it. `Record` writes the character's coordinates into `Location`. Limits: `Title` 32 characters, `Label` 16, `Location` 16, `Notes` 2048. The table heads do not sort.
- Books: the carried books and notes, main pack first, then each side pack. Using a book, carried or in the world, shows it on a Books page (opening one when none is open). A book not carried is in the list while open and is read only; walking away from it does not close it. When no Books page is left, the book closes. A writable page: typing stops at the page's limit; the page is sent when the text area loses the keyboard. `New Page` adds a page; `Delete Page` asks first.
- `Author` shows `Unknown` when the book has none. A name too long for the row is cut with an ellipsis and shown whole in a [tooltip](../08_menus_and_tooltips.md#tooltips).
- Feature pages: [Main menu window](../../guide/features/main_menu_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/quests/`](../../layouts/windows/quests/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `books` | [100%](../../layouts/windows/quests/books.json), [80%](../../layouts/windows/quests/books_80.json), [120%](../../layouts/windows/quests/books_120.json) | [80%](../../layouts/windows/quests/books_80.png), [100%](../../layouts/windows/quests/books_100.png), [120%](../../layouts/windows/quests/books_120.png) |
| `books_filled` | [100%](../../layouts/windows/quests/books_filled.json), [80%](../../layouts/windows/quests/books_filled_80.json), [120%](../../layouts/windows/quests/books_filled_120.json) | [80%](../../layouts/windows/quests/books_filled_80.png), [100%](../../layouts/windows/quests/books_filled_100.png), [120%](../../layouts/windows/quests/books_filled_120.png) |
| `contracts` | [100%](../../layouts/windows/quests/contracts.json), [80%](../../layouts/windows/quests/contracts_80.json), [120%](../../layouts/windows/quests/contracts_120.json) | [80%](../../layouts/windows/quests/contracts_80.png), [100%](../../layouts/windows/quests/contracts_100.png), [120%](../../layouts/windows/quests/contracts_120.png) |
| `contracts_filled` | [100%](../../layouts/windows/quests/contracts_filled.json), [80%](../../layouts/windows/quests/contracts_filled_80.json), [120%](../../layouts/windows/quests/contracts_filled_120.json) | [80%](../../layouts/windows/quests/contracts_filled_80.png), [100%](../../layouts/windows/quests/contracts_filled_100.png), [120%](../../layouts/windows/quests/contracts_filled_120.png) |
| `journal` | [100%](../../layouts/windows/quests/journal.json), [80%](../../layouts/windows/quests/journal_80.json), [120%](../../layouts/windows/quests/journal_120.json) | [80%](../../layouts/windows/quests/journal_80.png), [100%](../../layouts/windows/quests/journal_100.png), [120%](../../layouts/windows/quests/journal_120.png) |
| `journal_filled` | [100%](../../layouts/windows/quests/journal_filled.json), [80%](../../layouts/windows/quests/journal_filled_80.json), [120%](../../layouts/windows/quests/journal_filled_120.json) | [80%](../../layouts/windows/quests/journal_filled_80.png), [100%](../../layouts/windows/quests/journal_filled_100.png), [120%](../../layouts/windows/quests/journal_filled_120.png) |

## From the game

The server's contract list with the contract table's names, descriptions and places; the books' icons, pages, text and authors; the character's position for `Record`. See [../../guide/09_game_art.md](../../guide/09_game_art.md).
