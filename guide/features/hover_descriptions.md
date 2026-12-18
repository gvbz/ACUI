# Hover Descriptions

Resting the pointer on an item or a spell shows a card with its details, in place of the small name tooltip, with no examine window. An item the client has not seen in detail gets one quiet examine, and the card fills in when the answer comes. Holding Shift keeps an item's card in place and opens a second card for a spell or the item's enchantments. Player's view: [Hover Descriptions](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#hover-descriptions).

## Rules

### Where and when the card opens

| Hovered | Card |
|---|---|
| An item slot: Backpack page, pack windows, loot, vendor, trade, salvage, worn items | The item's card |
| A Shortcut Menu or Auxiliary Menu slot holding an item (the item a use of the slot would take) | The item's card |
| A Shortcut Menu or Auxiliary Menu slot holding a spell | The spell's card |
| A spell row in the Spellbook or the effects window | The spell's card |
| A Shortcut Menu or Auxiliary Menu slot holding a macro or a function, or an item that is not carried | The usual tooltip |
| A row of the [Global Inventory](global_inventory.md) | The item's card, from the saved record |

1. **Item slots:** the card opens at the moment the slot's tooltip would open, and in its place. With the option off, or nothing known of the item, the tooltip opens as before.
2. **Spell rows** have no tooltip of their own: the card opens after the pointer rests half a second on one row. It closes when the pointer leaves the row or a button is pressed; after a press it does not open again on that row until the pointer moves to another.
3. The card takes no clicks. It closes when the pointer leaves its slot and on any press (unless held, below).
4. One card at a time: a new card closes the one before.
5. Nothing opens while a right-click menu is open over that window.

### The item card

The head, then the sections in this order; a section with nothing to show is left out.

| Part | Shows |
|---|---|
| Head | Icon, name with material; salvage adds its units as "(85)". Under it, a muted line: armor and clothing "Covers ..." the body parts; other items their kind (Sword, Caster, Mana Kit), then the damage types of a weapon, the material and the workmanship word with its number (salvage: the average) |
| Main figures | As they apply: `Armor Level`; `Damage`, `Damage Modifier` or `Damage Bonus`, `Elemental Damage Bonus`, `Speed`, `Range`, `Ammunition`, `Attack Skill`, `Melee Defense`, `Missile Defense`, `Magic Defense`; a caster's spell damage against monsters and players, `Mana Conversion`; a stone's `Efficiency`, `Chance of Destruction`, `Stored Mana`; a kit's or food's figures; `Uses` as a bar; `Item Level` |
| Protections | The eight protections, slashing to nether, each word colored by its rating, with its number |
| `Ratings` | Small cells, four to a row: Dmg, Dmg Res, Crit, Crit Dmg, Crit Resist, CDR, Heal Boost, Nether Res, Life Resist, then Vitality |
| `Properties` | Imbues and rendings with their effect, slayer, Crushing Blow, Biting Strike, Armor Cleaving, Resistance Cleaving and the like |
| Tags | Small plates: Attuned, Bonded, Ivoryable, Dyeable, Retained, Unenchantable, Imbued, "Tinkered: 3", "Crafted by Name", a gem count, "Set: Name", Cannot Be Sold |
| `Spells` | Title with "Spellcraft 300" at the right; each of the item's own spells with its icon and name, "cast on use" for the spell a use casts; `Mana` as a blue bar, "now / max" and "1 point per 12 seconds"; `Cooldown` |
| `Requires` | What it takes to wield, use or activate it: level, skills, attributes, vitals, heritage, allegiance rank, the original owner |
| `Enchantments` | Title with "3 active" at the right; one line of short names ("Banes (7), Impenetrability") |
| Text | The item's own text: how it is used, else its short description, else its long one; left out when it only repeats the name. At most 3 lines on a card with spells or protections, else 6; the last cut with ... |
| Foot | `Value` and `Burden`; "?" for one not known |

- **Colors of values:** a value an enchantment raised is green (#76CC70), one it lowered is red (#E26054). A protection's number follows the same rule; its word keeps its rating color.
- **`Requires`:** a need the character meets is green, one it does not meet is red. With no character data, nothing is colored. A need that names a skill the game has no name for is not shown.
- **`Enchantments`:** the spells cast on the item; for a weapon or caster the character wields, also the character's active beneficial auras ("Aura of ..."), since those weapon spells are cast on the wielder. Each counted once.
- Spell names are in the spell color (#82B0FF).

### The spell card

Head: the spell's icon and name, its school under it. Rows: `Difficulty`, `Base Mana`, `Target` `Self` for a self spell, else `Range` when it has one, `Base Duration` in words ("90 minutes"). Then the spell's description (at most 6 lines) and, small and muted, its ingredients (at most 2 lines).

### The data a card needs

1. **Details** come first from the inventory store of the [Global Inventory](global_inventory.md), else from an earlier reply kept by the cards themselves.
2. **An item with no details** (or details saved before the card's extra values were kept) shows the **short card**: the head and the foot only, with the value and burden the client has. One quiet appraisal is sent at once: no window opens and nothing prints.
3. When the reply comes while the card is open, the card becomes the full card in place. The reply is kept, so the next hover shows the full card at once.
4. **One request per item:** none while one is waited for (10 seconds), none again within 10 seconds of the last, none for an item the client does not know. A refused appraisal leaves that item's card short.
5. A vendor's ware is found in the vendor's list.
6. **Global Inventory rows:** the logged-in character's carried item shows its slot's card (and may be appraised). Any other row (another character, a storage) is made from the saved record and never asks the server.

### Holding Shift (item cards only)

1. While either Shift key is down, the open item card is **held**: it stays when the pointer leaves its slot, and the pointer can move onto it. Shift pressed before the card opens holds it when it opens.
2. Under the pointer, a spell row or the `Enchantments` line gets a light band (#FFECB4 at 13%) and a second window opens beside the card: that spell's card, or the enchantments window. Moving to another such row swaps it; leaving them closes it.
3. **Enchantments window:** title `Enchantments` with "3 active" at the right; each enchantment's name in the spell color with a short effect line under it. With no short line for that spell, the game's description sentence, at most two lines, the second cut with ...
4. **Releasing Shift** closes the second window, and the card too unless the pointer rests on the card's own slot.
5. A held card also closes when the game loses focus (Shift then counts as up), when its slot goes away (item moved, used up, window closed), or when the client no longer knows the item. This is checked five times a second while held.
6. A press still closes the card; Shift and a click on a slot still select a range.

### Placement

1. **The card:** its top left just past the lower right corner of the cursor picture as drawn, plus 2 px, on both axes (the [tooltip](../../standards/windows/tooltip.md)'s place).
2. With no room at the right, it goes left of the pointer, as far from it as half the right-hand distance, rounded up (at least 2 px).
3. Kept inside the screen; taller than the room under the pointer, it moves up. It never covers the pointer.
4. **The second window:** 2 px right of the card; with no room, 2 px left of it; kept on the screen. A spell's card sits with its top 13 px above the hovered row's band. The enchantments window has its foot on the card's foot, its top never above the card's top.

All distances in design px, scaled with `Interface Scale`.

## What it needs from the client

- For the hovered item: name, material, icon with overlay, underlay and effects, class, value, burden, uses, workmanship, coverage, equip places, the spell a use casts, and whether the character wields it.
- The full appraisal reply: properties, spells in order with the ones cast on the item marked, armor levels, protections, ratings, weapon profile, and which values enchantments raised or lowered.
- An appraisal request whose reply opens no window and prints nothing, and the appraisal reply event.
- The character's level, heritage, allegiance rank, skills with training, attributes and vitals (current and base), and active enchantments.
- The game's tables: spell names, icons and examination text; skill, material, creature-type, heritage and set names.
- The Shift key's state and the application's focus.
- The short effect lines are a table bundled with this client, made from a server's spell data. Another client can build its own table, or always show the game's spell description.

## Options and saved state

- `Hover Descriptions` (Settings, Game Play, under User Interface Options): on by default, acts at once, saved per computer. In effect only while AC++ is on.
- Off: item slots show the small name tooltip as before, and spell rows in the Spellbook and the effects window show nothing.
- The details kept from replies last for the session only.

## Edge cases

- **The reply comes after the card closed:** it is kept; the next hover shows the full card.
- **No reply in 10 seconds:** the next hover may ask once more.
- **The item moves or is used up while its card is held:** the card closes.
- **Another program comes to the front while Shift is held:** the held card closes.
- **A spell the table does not have:** no second window for that row.
- **Card near a screen edge:** it flips to the left or moves up, as above; the second window flips the same way.

## Windows and pieces

- [Hover card](../../standards/windows/hover_card.md): the card's layout, fonts and sizes. Layout data: [layouts/windows/hover_card/](../../layouts/windows/hover_card/).
- [Tooltip](../../standards/windows/tooltip.md): the place and the tooltip it replaces. Layout data: [layouts/windows/tooltip/](../../layouts/windows/tooltip/).
- Pieces: `tooltip` as the card's ground. Borders, rules, plates, bars and the band are drawn.
