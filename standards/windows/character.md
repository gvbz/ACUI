# Character

![Character section, Attributes page: the character's name, level and experience at the left, the attributes and vitals list at the right, the box for raising the selected row under it](../images/attributes.png)

Six pages of the main menu window with the character's statistics: raise attributes, vitals and skills, pick a display title, and read the rest of the character's record. Frame and tabs: [main_menu_window.md](main_menu_window.md).

## Layout

Each page has the section's content area: 840 by 582 (the page body less 16 on every side). Rows are 28 high unless said otherwise. See [Page layout](../05_controls.md#page-layout).

### Attributes and Skills

| Part | Size and place |
|---|---|
| Left column | 367.2 wide at 16, 24 from the right column; centered: name (22 high), heritage and player killer lines (21 each), rule (6) 12 under them |
| Level | bold 46 on a 48 line, `#F6EAB3`, 18 under the rule; then `Luminance`, `Total XP`, `XP to Next Level` 12 apart, and the level bar (24) 12 in from each side |
| Right column | 448.8 wide; headings 20 high with 10 above and 4 below |
| Lists | Attributes ends after its last row (320), no scrollbar; Skills is 428 high and scrolls: `Specialized Skills`, `Trained Skills`, `Untrained Skills`, `Unusable Skills` |
| Raise box | 14 under the list; 140 high on Skills, down to the bottom line |

Rows have the icon (22 for attributes and vitals, 20 for skills), the name, the base value in brackets and the buffed value. Every other row is shaded black at 60%; the selected row has a line of 1 in `#CAB06D` inside its edge. The raise box: the selected row's name and value (bold 17), the buff bonus in green; the `XP to Raise` bar (30 high, the cost at its right); `Unassigned Experience`; `Skill Credits Available`. A column of 44 at the right holds the raise arrows (30 by 26): `+10` beside the bar, the single arrow on the next row. An untrained skill shows `Skill Credits to Train` with one arrow instead.

![Skills page with the Specialized and Trained Skills groups and the raise box](../images/character_skills.png)

### Titles

Heading `All Available Titles` over a list 516 by 554 (rows 32), at 16 from the left and 44 from the top. A column of 300 at the right: heading `Current Display Title`, the title (bold 17), the button `Set as Display Title` (276 by 32).

![Titles page: the list of titles and the current display title with its button](../images/character_titles.png)

### Information

Two scroll boxes to the bottom line, 362.7 and 453.3 wide with a 24 gap. Left: `Character`, `Resistances`, `Innate Attributes`, `Masteries`, `Burden`. Right: `Luminance Augmentations`, `Augmentations`. Rows have 2 between them and 14 after a group. Read only.

![Information page with its two boxes of groups](../images/character_information.png)

### Cantrips and Luminance

`Cantrips`: one box of 840 by 582. Headings `Attributes`, `Armor and Wards`, `Specialized Skills`, `Trained Skills`, `Essence and Vitality`, `Sets`, `Other Bonuses`, each after the first 14 lower. A row: the spell icon (22) at 10, the name at 42, the level at 300 (`Minor` to `Legendary` in `#79D279`, `(2)` when two items give it, `-` in `#A8A49A` for none), the item it comes from at 460 in `#A8A49A`.

![Cantrips page grouped by Attributes and Armor and Wards](../images/cantrips.png)

`Luminance`: the value row `Luminance Spent` (spent, total and percent in `#79D279`), then a box 12 lower to the bottom line. A heading per seer (`Seer: Nalicana`, `Seer: Ka'hiri`, `Seer: Shade of Lady Adja`, `Seer: Liam of Gelid`, `Seer: Lord Tyragar`). A row: the count (`5/5`) right-aligned in 10 to 76, in `#79D279` when full, `#E2C456` when partly done, `#A8A49A` at 0; the aura's name at 92; its description at 300 in `#A8A49A`.

![Luminance page: Luminance Spent over the seers and their auras](../images/luminance.png)

## Pieces

| Family | Used for |
|---|---|
| `rule`, `rule_gem` | Rule over the level |
| `meter_xp`, `meter_raise` | Level bar and `XP to Raise` bar, the full piece cut at the share done |
| `raise` | `+10`, single raise and train arrows; `disabled` when there is not enough experience or credit |
| `inset` | Raise box |
| `list_box` | Every list and scroll box |
| `heading_marker`, `heading_line` | Group headings |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Scrollbars, shown only when there is something to scroll |
| `row`, `button_red` | Titles list rows; `Set as Display Title` |
| `tooltip` | Skill description |

## Behavior

- Opens from the `Character` section tab, the target window's Character gem, or a key: each page has a command in the keybind group `Main Menu`; only `Character: Skills` has a default key (K).
- Click a row to select it; the first row is selected when the page opens, so the raise box is never empty. Raising sends at once on every click, with no wait for the server's answer. `+10` raises ten points, the single arrow one. Training an untrained skill asks first, in a [question window](../07_windows.md#question-windows) (`Train Skill`, `Cancel` and `Train`).
- Skill rows show the skill's description as a [tooltip](../08_menus_and_tooltips.md#tooltips) after half a second. Attribute and vital rows have none. Cantrips and Luminance follow changes by themselves, with no refresh button.
- Titles: `Set as Display Title`, or a double click on a title, makes it the display title. Until a title is clicked the current one is selected.
- Feature pages: [Main menu window](../../guide/features/main_menu_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/character/`](../../layouts/windows/character/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `attributes` | [100%](../../layouts/windows/character/attributes.json), [80%](../../layouts/windows/character/attributes_80.json), [120%](../../layouts/windows/character/attributes_120.json) | [80%](../../layouts/windows/character/attributes_80.png), [100%](../../layouts/windows/character/attributes_100.png), [120%](../../layouts/windows/character/attributes_120.png) |
| `attributes_filled` | [100%](../../layouts/windows/character/attributes_filled.json), [80%](../../layouts/windows/character/attributes_filled_80.json), [120%](../../layouts/windows/character/attributes_filled_120.json) | [80%](../../layouts/windows/character/attributes_filled_80.png), [100%](../../layouts/windows/character/attributes_filled_100.png), [120%](../../layouts/windows/character/attributes_filled_120.png) |
| `cantrips` | [100%](../../layouts/windows/character/cantrips.json), [80%](../../layouts/windows/character/cantrips_80.json), [120%](../../layouts/windows/character/cantrips_120.json) | [80%](../../layouts/windows/character/cantrips_80.png), [100%](../../layouts/windows/character/cantrips_100.png), [120%](../../layouts/windows/character/cantrips_120.png) |
| `cantrips_filled` | [100%](../../layouts/windows/character/cantrips_filled.json), [80%](../../layouts/windows/character/cantrips_filled_80.json), [120%](../../layouts/windows/character/cantrips_filled_120.json) | [80%](../../layouts/windows/character/cantrips_filled_80.png), [100%](../../layouts/windows/character/cantrips_filled_100.png), [120%](../../layouts/windows/character/cantrips_filled_120.png) |
| `information` | [100%](../../layouts/windows/character/information.json), [80%](../../layouts/windows/character/information_80.json), [120%](../../layouts/windows/character/information_120.json) | [80%](../../layouts/windows/character/information_80.png), [100%](../../layouts/windows/character/information_100.png), [120%](../../layouts/windows/character/information_120.png) |
| `information_filled` | [100%](../../layouts/windows/character/information_filled.json), [80%](../../layouts/windows/character/information_filled_80.json), [120%](../../layouts/windows/character/information_filled_120.json) | [80%](../../layouts/windows/character/information_filled_80.png), [100%](../../layouts/windows/character/information_filled_100.png), [120%](../../layouts/windows/character/information_filled_120.png) |
| `luminance` | [100%](../../layouts/windows/character/luminance.json), [80%](../../layouts/windows/character/luminance_80.json), [120%](../../layouts/windows/character/luminance_120.json) | [80%](../../layouts/windows/character/luminance_80.png), [100%](../../layouts/windows/character/luminance_100.png), [120%](../../layouts/windows/character/luminance_120.png) |
| `luminance_filled` | [100%](../../layouts/windows/character/luminance_filled.json), [80%](../../layouts/windows/character/luminance_filled_80.json), [120%](../../layouts/windows/character/luminance_filled_120.json) | [80%](../../layouts/windows/character/luminance_filled_80.png), [100%](../../layouts/windows/character/luminance_filled_100.png), [120%](../../layouts/windows/character/luminance_filled_120.png) |
| `skills` | [100%](../../layouts/windows/character/skills.json), [80%](../../layouts/windows/character/skills_80.json), [120%](../../layouts/windows/character/skills_120.json) | [80%](../../layouts/windows/character/skills_80.png), [100%](../../layouts/windows/character/skills_100.png), [120%](../../layouts/windows/character/skills_120.png) |
| `skills_filled` | [100%](../../layouts/windows/character/skills_filled.json), [80%](../../layouts/windows/character/skills_filled_80.json), [120%](../../layouts/windows/character/skills_filled_120.json) | [80%](../../layouts/windows/character/skills_filled_80.png), [100%](../../layouts/windows/character/skills_filled_100.png), [120%](../../layouts/windows/character/skills_filled_120.png) |
| `titles` | [100%](../../layouts/windows/character/titles.json), [80%](../../layouts/windows/character/titles_80.json), [120%](../../layouts/windows/character/titles_120.json) | [80%](../../layouts/windows/character/titles_80.png), [100%](../../layouts/windows/character/titles_100.png), [120%](../../layouts/windows/character/titles_120.png) |
| `titles_filled` | [100%](../../layouts/windows/character/titles_filled.json), [80%](../../layouts/windows/character/titles_filled_80.json), [120%](../../layouts/windows/character/titles_filled_120.json) | [80%](../../layouts/windows/character/titles_filled_80.png), [100%](../../layouts/windows/character/titles_filled_100.png), [120%](../../layouts/windows/character/titles_filled_120.png) |

## From the game

Attribute, vital and skill icons, skill descriptions, the title list, the character's properties and enchantments, worn items' spells, and spell icons. See [../../guide/09_game_art.md](../../guide/09_game_art.md).
