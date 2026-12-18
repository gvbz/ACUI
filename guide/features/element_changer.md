# Element Changer

Seven Shortcut Menu slots, one per element, that switch every war magic spell on the page to another element. One set of spell slots then serves all seven elements: a bolt stays a bolt of the same level, only its element changes. The player picks the element by pressing a changer; nothing is chosen from the target. Player's view: [Element Changer](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#element-changer).

## Rules

### Placing the changers

1. The player chooses `Element Changer` in the [macro window](macros_and_functions.md), opened from any slot of the page, and presses `Save`.
2. The question `Replace slots 1 to 7 of the top row on this page?` is asked, `Yes` at the left, `No` at the right. `No` changes nothing; the macro window stays open.
3. `Yes` puts the seven changers in slots 1 to 7 of the highest row shown (by `Shortcut Menu Rows`), on the page the window was opened for, whatever slot the window was opened from. What those slots held is replaced; a macro running from one of them stops. The window closes.

| Slot | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Element | Fire | Frost | Acid | Lightning | Pierce | Bludgeon | Slash |

- A changer is an ordinary slot afterwards: it has a key, can be dragged to another slot (they swap), and is gone when dragged out or cleared, until `Element Changer` is saved again. Its menu is the plain one: `Set Key...`, `Add Macro...`, `Clear Slot`.
- Its icon is the icon of that element's level 1 bolt (the lowest spell id). Its tooltip title is "Element Changer: " and the element, as in "Element Changer: Fire".
- Each page has its own changers; changers on another page are not used.

### Pressing a changer

A click or the changer's key. It is always available in the world. For every slot of the page shown, in all four rows, shown or not:

1. A slot that is not a spell (item, macro, function, another changer) is left as it is.
2. A spell that is not a war spell of the table below is left as it is.
3. A war spell already of the pressed element is left as it is.
4. Otherwise the slot becomes the spell of the same form and level in the pressed element, with that spell's name and icon. When there is no such spell, the slot is left as it is.

- The new spell need not be known: the slot is switched and then drawn not available, `This spell is not known.`
- One press changes the page once and saves it. Other pages are not touched.

### The table of war spells

Built once from the game's spell data, as soon as it is loaded. A spell is in it when all hold:

- Its school is War Magic.
- Its level is 1 to 8.
- Its spell category is one of the war forms below. Each form has seven categories in a fixed order: acid, bludgeon, cold, electric, fire, pierce, slash (cold is frost, electric is lightning).

| Form | First category | Categories |
|---|---|---|
| Bolt and arc | 117 | 117 to 123 |
| Blast | 131 | 131 to 137 |
| Burst | 138 | 138 to 144 |
| Volley | 207 | 207 to 213 |
| Ring | 222 | 222 to 228 |
| Wall | 229 | 229 to 235 |
| Strike | 236 | 236 to 242 |
| Streak | 243 | 243 to 249 |

- **Bolt or arc:** both share a category. A spell whose name has the word "Arc" (a whole word, capital A, so "Arcane" is not one) is an arc. One event spell, Egg Bomb, is an arc whose name lacks the word.
- **Several spells with one form, level and element** (creature versions): the one with the lowest id is switched to. Magic Bolt (spell 57) is never switched to; it is still switched from.

### The orange ring

- The changer of the element that every war spell on the page shown has gets the orange ring (#FF9A2E, 2 px, inside the slot's line). All four rows count.
- With war spells of mixed elements, or none, no changer has the ring.
- Spells that were left as they were because their element has no counterpart keep their element, so they can leave the page mixed.

## What it needs from the client

- From the game's spell data, for each spell: school, spell category, level, name and icon. Nothing about creatures, targets or their resistances is used.
- The known spells, for the not-available look of a switched spell.

## Options and saved state

- No option. The changers are ordinary slots, saved with the page per server and character, each with its element.
- `Shortcut Menu Rows` decides only where the changers are placed; changing it later does not move them.

## Edge cases

- **Spell data not loaded yet:** no spell is switched until the table is built.
- **Fewer rows after placing:** changers in a row no longer shown still work by their keys.
- **One row shown:** the changers go in slots 1 to 7 of row 1.
- **A spell slot of another school** (life, creature, item, void) is never switched.

## Windows and pieces

- Window: [Shortcut Menu](../../standards/windows/shortcut_menu.md), layout data in [layouts/windows/shortcut_menu/](../../layouts/windows/shortcut_menu/); the question uses the [Question window](../../standards/windows/question.md).
- Where it is chosen: [Macro window](../../standards/windows/macro_window.md).
- Slots: [Slots](../08_slots.md). The changers draw as any filled slot, `slot_filled_ready`, with the element's icon.
