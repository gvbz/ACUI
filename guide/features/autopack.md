# Autopack

Rules that sort the carried items into chosen packs. Each rule names a pack and up to 8 conditions; a click on `Autopack` moves every item to the pack of the first rule it matches. Rules are made by hand, from a selected item, or imported from a loot profile of the older loot plugins. Player's view: [Autopack](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#autopack).

## Rules

### A rule

| Part | Values |
|---|---|
| On or off | The check box in the rule's row. A new rule is on |
| Name | Free text; a new rule is named `New Rule` |
| Pack | `Main Pack`, or Pack 1 to Pack 8 |
| Conditions | 0 to 8 |

- **Pack N** is the Nth side pack counted down the packs column, foci not counted. The main pack is always `Main Pack`.
- A rule matches an item when **every** condition matches. A rule with no condition matches nothing.
- **At most 256 rules,** one list per character.

### Conditions

| Field | Tests | Value | Matches when |
|---|---|---|---|
| `Name` | `matches` | A pattern | The pattern matches the item's name |
| `Inscription` | `matches` | A pattern | The item has an appraisal this session and the pattern matches its inscription |
| `Object Class` | `is` | A class from a list | The item's class is that class |
| `Coverage` | `is`, `includes` | Body part boxes | See below |
| `Equip Slot` | `is`, `includes` | Slot boxes | See below |
| `Material` | `is` | One of the 77 materials | The item has a material and it is that one |
| `Value` | `at least`, `at most` | A whole number | The item's value in pyreals is at least, or at most, the number |

- **Patterns:** choices separated by a vertical bar (|); empty choices are ignored; any choice that matches is enough. A choice matches anywhere in the text, upper and lower case kept apart. A choice that starts with ^ must be at the start of the text; one that ends with $ must be at its end; with both it must be the whole text. An empty pattern matches nothing. These are not regular expressions: no other character is special.
- **Name** is the item's name as the server sends it.
- **Inscription** is read only from an appraisal the client already got this session; Autopack never asks for one. An item not appraised this session never matches an `Inscription` condition.
- **Object Class:** the client's classification of items into the classic plugin framework's object classes (Decal's ObjectClass numbers and names).
- **Coverage:** nine boxes, `Head`, `Chest`, `Abdomen`, `Upper Arms`, `Lower Arms`, `Hands`, `Upper Legs`, `Lower Legs`, `Feet`. A body part's under layer and outer layer both count as that part. The item's coverage is the one the server sent; with none, the game's own rule from its equip places.
- **Equip Slot:** fourteen boxes, `Necklace`, `Bracelet`, `Ring`, `Trinket`, `Cloak`, `Melee Weapon`, `Missile Weapon`, `Ammunition`, `Held`, `Shield`, `Two-Handed`, `Blue Aetheria`, `Yellow Aetheria`, `Red Aetheria`. Left and right of a pair are one slot. Body armor places are not slots here. Read from the places the item can be worn.
- **`is`:** the item's set of parts (or slots) is exactly the checked set. **`includes`:** the item has every checked part, and may have more. No box checked matches nothing.
- A new condition is `Name` `matches` with an empty pattern. Changing a condition's field resets its test and value to that field's first test and an empty value (`Object Class`: the first class; `Material`: the first material).

### Which pack wins

1. Rules are checked from the top.
2. The first rule that is **on** and matches decides the pack. Rules below it are not looked at.
3. An item that no rule matches stays where it is.

### A run

A run happens only when the window's `Autopack` button is clicked. Nothing runs on pickup or on its own; the key command opens the window, it does not run the rules.

1. **Available** when `Enable Autopack` is on, the inventory is known, at least one rule is on, and no series of moves runs.
2. The plan is made once, at the click, over every item in the main pack and the side packs, in inventory order (the main pack, then the side packs down the column, slot after slot).
3. **Never moved:** worn items, the side packs themselves, foci, and items in a focus.
4. For each item: the first matching rule's pack. Then, in this order:
   - Already in that pack: stays.
   - Protected (marked, or in a protected pack): stays.
   - The rule's pack does not exist (fewer side packs than its number): stays.
   - The pack is full: stays. Room is counted as the plan goes: an item planned to leave a pack makes room for one planned to come in later.
   - Otherwise a move to the end of that pack.
5. The moves run as one series, one at a time, each sent after the server's answer to the one before (an item in its new pack), 4 seconds at most per step. A step that cannot go (no room, item gone, no answer) is skipped.
6. **Progress** for more than one move: text at the pointer, "Moving Items: 4 of 23", with the hourglass.
7. **Escape** stops the run after the step in progress.
8. **At the end,** if any move was skipped or not sent: one chat line, "21 of 23 items moved." No question before a run, no line when every move went.
9. Nothing to move: nothing happens.

### The window's buttons

| Button | Available | Does |
|---|---|---|
| `New Rule` | Fewer than 256 rules | An empty rule after the selected one (at the end with none selected), selected |
| `Delete Rule` | A rule selected | Removes it, no question; the next rule is selected, or the one before at the end |
| `Add Selected Item` | Fewer than 256 rules, and the selected object is an item in the main pack or Pack 1 to Pack 8 | A rule after the selected one: named as the item; conditions `Name` `matches` the exact name (^name$), `Object Class` `is` its class, and, when it has them, `Coverage` `is` its parts, `Equip Slot` `is` its slots, `Material` `is` its material; pack: the pack it is in now |
| `Move Up`, `Move Down` | A rule selected, not at that end | Swaps it with its neighbor |
| `Import` | Fewer than 256 rules, no file picker open | See below |
| `Add Condition` | A rule selected with fewer than 8 conditions | Adds one, scrolled into view |
| `Remove` | Always, on its condition line | Removes that condition |
| `Clear All` | At least one rule | Asks `Clear all rules?` with `Clear All` and `Cancel`; `Clear All` removes every rule |
| `Autopack` | See A run | Runs the rules now |

The `Matches` column shows a rule's conditions in one line, joined by a middle dot: "Name: Aegis · Class: Armor · Coverage: includes Chest · Value: at least 100".

### Import

`Import` opens a file picker for a loot profile in the text format of the classic loot plugins (VTank, Mag-Tools, Utility Belt).

- Only the profile's rules that **keep an item in a numbered pack** are imported, as Autopack rules to that pack (0 is `Main Pack`, 1 to 8 are Pack 1 to Pack 8). A rule with another action is skipped and counted. Heading and spacer rows (plain keep rules that are off) are passed over without a count.
- What converts: name and inscription patterns; object class; value at least, at most, or equal (equal becomes both an at least and an at most condition); coverage, equip slots and material when they ask for an exact value the lists above can hold. A rule disabled in the profile comes in off.
- Skipped: a rule with anything else, a pack number outside 0 to 8, or more than 8 conditions after conversion.
- The rules are added **after** the existing ones, in the profile's order, until the list holds 256.
- One chat line: "Autopack: 3 rules added, 2 skipped." with ", 4 did not fit (256 at most)" when the list filled. When anything was skipped or did not fit, the same line shows as a notice on screen too.
- A file that cannot be read, or is not such a profile, gives a chat line naming the file and the reason; nothing is added.

## What it needs from the client

- The inventory: the main pack, side packs in column order with their slot counts, foci, items per slot, worn items.
- Each item's name, weenie class, coverage (or its equip places to infer it), equip places, material and value, and the client's object-class classification.
- The appraisal replies already received this session, to read inscriptions. This client keeps every reply of the session through its plugin system; another client must keep the last reply per item itself.
- The protection marks ([Protected items and packs](protected_items.md)).
- The server's move-item request with a target slot, and the inventory updates that answer it.
- The world selection (for `Add Selected Item`), a file picker, a question window, chat and notices.

## Options and saved state

- `Enable Autopack` (Settings, Game Play, under User Interface Options): on by default, saved per computer. Off: the gem is drawn not available, the window closes, its key does nothing, no run starts, and a run in progress stops as with Escape.
- The rule list is saved per character, on this computer, at every change.
- The selected rule is remembered per character for the session; the window opens on it.
- The window's place is saved per computer. The key command `Autopack` opens and closes the window; it has no key at first.

## Edge cases

- **A rule's pack number is above the number of side packs:** its items stay (counted as no such pack).
- **The target pack fills during the run** (an item picked up meanwhile): that step is skipped.
- **An item moves or is used up during the run:** its step is skipped.
- **A rule is changed during a run:** the run goes on with the plan made at the click.
- **Two rules match:** only the upper one counts, even when its pack is full.
- **A protected pack as the target:** items still go into it; only the item's own protection, or its current pack's, keeps it.
- **The import fills the list:** the rest are counted as did not fit.

## Windows and pieces

- [Autopack window](../../standards/windows/autopack.md): layout, columns, condition lines. Layout data: [layouts/windows/autopack/](../../layouts/windows/autopack/).
- [Backpack page](../../standards/windows/backpack.md): the `Autopack` gem. [Question window](../../standards/windows/question.md) for `Clear All`.
- Pieces: `gem_off`, `gem_on`, `gem_disabled` with `sym_autopack_off`, `sym_autopack_on`; `row_ready`, `row_selected`, `check_off`, `check_on`, `button_red`, `input`, `drop_ready`, `drop_list`, `drop_row_ready`, `list_box`, `tooltip`.
