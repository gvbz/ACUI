# Community

![Allegiance page: the allegiance's name and rank, Monarch and Patron, the Vassals list](../images/community_allegiance.png)

Four pages of the [main menu window](main_menu_window.md) for the character's allegiance, fellowship, friends and squelch list. The window's frame and tabs are on that page.

## Layout

Each page fills the page area under the two tab rows, 872 by 614, with 16 of padding on every side.

| Part | Place and size |
|---|---|
| Left column (`Allegiance`, `Fellowship`) | x 16, 330 wide |
| `Vassals` and `Fellows` box | x 370, y 44, 486 by 554, the same on both pages |
| Table (`Friends`, `Squelch`) | x 16, y 16, 516 by 582; head row and rows 29 high |
| Second table column (`Status`, `Type`) | 165 wide at the table's right edge |
| Right column (`Friends`, `Squelch`) | 300 wide at the content's right edge, controls 12 in |
| Buttons, fields | 32 high |

### Allegiance

The allegiance's name, bold 17 px in `#F6EAB3`, and the line `Rank: <title> [<rank>] · Followers: <n>` in `#A8A49A`, both centered on the column; a rule with a gem; `Monarch` with the monarch's name and `<n> Followers`; `Patron` with the patron's name and title; `Ignore Allegiance Requests`; `Swear`, `Break` and `Kick`, 96 wide, 8 apart. With no monarch row (the character is the monarch, or has no allegiance) Monarch is left out; when the patron is the monarch, one heading reads `Patron / Monarch`. `Vassals` lists list rows 32 high: the vassal's titled name and `XP Produced: <n>` in `#A8A49A` at the right.

### Fellowship

![Fellowship page in a fellowship: the options, the six buttons, three fellows with their vitals bars](../images/community_fellowship.png)

Outside a fellowship, a column 306 wide at x 28: `You do not belong to a fellowship.`, a short help text, the gem rule, `Fellowship Name` over its field (at most 32 characters), the four options, and `Create Fellowship` across the column. In one: the fellowship's name and `<n> Members`, the gem rule, the four options (`Ignore Fellowship Requests`, `Automatically Accept Fellowship Requests`, `Share Fellowship Experience and Luminance`, `Share Fellowship Loot`; 8 apart, a long label wraps), then `Leader`, `Quit`, `Open` over `Recruit`, `Dismiss`, `Disband`: each a third of the column less the gaps, 8 apart, the rows 40 apart. `Fellows` has `Level / XP Share` in `#A8A49A` at its end. Each fellow is a block 58 high: the name, and `<level>/<share>%` in `#79D279` at the right (`<level>/0%` while experience is not shared; `<level>/--` while it is shared and a fellow's level cost is not known); under them three bars 20 high for health, stamina and mana, 6 apart, 10 in from each side, each with `<current>/<maximum>` centered, bold 10 px, `#F9F9F3` with a black outline.

### Friends

![Friends page: the Friend and Status table with a selected and a hovered row, the selected friend with Send Tell and Remove, Add a Friend](../images/community_friends.png)

Table `Friend`, `Status`: online friends first, then by name; an online name in `#F9F9F3` with `Online` in `#79D279`, an offline name and `Offline` in `#A8A49A`. Right: the selected friend's name as a heading with `Send Tell` and `Remove`; `Add a Friend`, with `Friend Name` over a field 172 wide and the low button `Add`, 96 wide, 8 after it; `Appear Offline` 20 under the field.

### Squelch

![Squelch page: the Squelch and Type table with a selected and a hovered row, the selected entry with Remove, the Character field and both squelch buttons](../images/community_squelch.png)

Table `Squelch`, `Type` (`Character` or `Account`), by name. Right: the selected entry's name as a heading with `Remove`; `Squelch`, with `Character` over a field 276 wide; `Squelch Character` and `Squelch Account` across the column, 40 apart.

## Pieces

| Family | Used for |
|---|---|
| `heading_marker`, `hairline`, `heading_line` | Headings |
| `rule`, `rule_gem` | Rule under the name on `Allegiance` and `Fellowship` |
| `check` | Options, `Ignore Allegiance Requests`, `Appear Offline` |
| `button_red`, `button_red_low` | Buttons; the low one for `Add` |
| `input` | `Fellowship Name`, `Friend Name`, `Character` fields |
| `list_box` | `Vassals` and `Fellows` box, the tables' box |
| `row` | Vassal rows |
| `meter_vital_sm_health`, `meter_vital_sm_stamina`, `meter_vital_sm_mana` | Fellows' vitals bars, the full piece cut at the share |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Scrollbar, shown only when the list is longer than its box |

Fellow blocks and table rows have no piece: a hovered row's ground is `#261E13`, a selected one's `#41321A`; in a fellow's block the ground lies under the vitals bars, their empty part included; the table ground is `#070708`, its head text `#CAB06D`.

## Behavior

- L opens `Fellowship`; every page has its own key command. Lists scroll by one row or block. A click on a row selects it; the selection is kept per window. Buttons that cannot act, or wait for a name, are drawn not available.
- `Swear` swears to the player selected in the world, when the character has no patron. `Break` needs a patron, `Kick` a selected vassal. `Swear` and `Kick` ask with the game's own text (`No`, `Yes`); `Break` asks `Break allegiance with <name>?` (`Cancel`, `Break`). See [Question windows](../07_windows.md#question-windows).
- `Create Fellowship` waits while the name is empty; Enter in the field creates. `Open` reads `Close` while the fellowship is open. `Leader` and `Dismiss` need the leader and a selected fellow other than the character; `Open` and `Disband` only the leader. `Recruit` needs the leader or an open fellowship, fewer than 9 fellows and a player selected in the world. `Quit` by the leader hands the lead to another fellow first. `Quit` and `Disband` do not ask.
- The check boxes are character options: a click sets the option, and they follow the server.
- `Send Tell` (an online friend) opens the chat input with a tell to that friend. `Remove` asks `Remove <name> from your friends?` (`Cancel`, `Remove`). `Add` waits while the field is empty; Enter adds; the field clears when the name is taken. At most 50 friends.
- On `Squelch`, Enter squelches the character; both buttons wait while the field is empty; `Remove` does not ask. At most 50 entries.
- Feature pages: [Main menu window](../../guide/features/main_menu_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/community/`](../../layouts/windows/community/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `allegiance` | [100%](../../layouts/windows/community/allegiance.json), [80%](../../layouts/windows/community/allegiance_80.json), [120%](../../layouts/windows/community/allegiance_120.json) | [80%](../../layouts/windows/community/allegiance_80.png), [100%](../../layouts/windows/community/allegiance_100.png), [120%](../../layouts/windows/community/allegiance_120.png) |
| `allegiance_filled` | [100%](../../layouts/windows/community/allegiance_filled.json), [80%](../../layouts/windows/community/allegiance_filled_80.json), [120%](../../layouts/windows/community/allegiance_filled_120.json) | [80%](../../layouts/windows/community/allegiance_filled_80.png), [100%](../../layouts/windows/community/allegiance_filled_100.png), [120%](../../layouts/windows/community/allegiance_filled_120.png) |
| `fellowship` | [100%](../../layouts/windows/community/fellowship.json), [80%](../../layouts/windows/community/fellowship_80.json), [120%](../../layouts/windows/community/fellowship_120.json) | [80%](../../layouts/windows/community/fellowship_80.png), [100%](../../layouts/windows/community/fellowship_100.png), [120%](../../layouts/windows/community/fellowship_120.png) |
| `fellowship_filled` | [100%](../../layouts/windows/community/fellowship_filled.json), [80%](../../layouts/windows/community/fellowship_filled_80.json), [120%](../../layouts/windows/community/fellowship_filled_120.json) | [80%](../../layouts/windows/community/fellowship_filled_80.png), [100%](../../layouts/windows/community/fellowship_filled_100.png), [120%](../../layouts/windows/community/fellowship_filled_120.png) |
| `friends` | [100%](../../layouts/windows/community/friends.json), [80%](../../layouts/windows/community/friends_80.json), [120%](../../layouts/windows/community/friends_120.json) | [80%](../../layouts/windows/community/friends_80.png), [100%](../../layouts/windows/community/friends_100.png), [120%](../../layouts/windows/community/friends_120.png) |
| `friends_filled` | [100%](../../layouts/windows/community/friends_filled.json), [80%](../../layouts/windows/community/friends_filled_80.json), [120%](../../layouts/windows/community/friends_filled_120.json) | [80%](../../layouts/windows/community/friends_filled_80.png), [100%](../../layouts/windows/community/friends_filled_100.png), [120%](../../layouts/windows/community/friends_filled_120.png) |
| `squelch` | [100%](../../layouts/windows/community/squelch.json), [80%](../../layouts/windows/community/squelch_80.json), [120%](../../layouts/windows/community/squelch_120.json) | [80%](../../layouts/windows/community/squelch_80.png), [100%](../../layouts/windows/community/squelch_100.png), [120%](../../layouts/windows/community/squelch_120.png) |
| `squelch_filled` | [100%](../../layouts/windows/community/squelch_filled.json), [80%](../../layouts/windows/community/squelch_filled_80.json), [120%](../../layouts/windows/community/squelch_filled_120.json) | [80%](../../layouts/windows/community/squelch_filled_80.png), [100%](../../layouts/windows/community/squelch_filled_100.png), [120%](../../layouts/windows/community/squelch_filled_120.png) |

## From the game

Names, allegiance titles (by rank, heritage and gender), ranks, followers, fellows' levels and vitals, and the text of the swear and kick questions. See [Text](../../guide/09_game_art.md#text).
