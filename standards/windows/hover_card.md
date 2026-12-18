# Hover card

![Hover card on a caster: icon and name in gold, Nether Spell Damage in two cells, defense rows, Properties, four tags, Spells with a mana bar, Requires in green, Value and Burden](../images/hover_item.png)

The details of an item or a spell, shown when the pointer rests on it. No examine needed. General rules: [Hover card](../08_menus_and_tooltips.md#hover-card).

## Layout

351 wide, as tall as its content. Inside the [thin border](../04_frames.md#the-thin-border), on the tooltip's ground. Side margin 14; rows 23. A thin rule in `#907854` between sections.

| Part | Text and size |
|---|---|
| Head | Icon 37 on a plate; name bold 17 gold, up to two lines; one muted line under it, 14 (an item's kind, coverage or material; a spell's school) |
| Main figures | Label 15 muted, value at the right; a large value bold 21 |
| Section titles | Bold 14 gold; a muted 14 text at the right (`Spellcraft 361`, `6 active`) |
| Protections | Eight in two columns: protection icon 18, word 14, number bold 15 |
| `Ratings` | Cells four across, each a quarter of the row, 42 high: plate `#1E1913` with a `#3C3224` edge, value bold 17, label 12 muted under it |
| Tags | Small plates, bold 14 gold: `Attuned`, `Bonded`, `Imbued`, `Tinkered: 13`, `Crafted by <name>`, `Set: <name>` and others |
| `Spells` | Icon 18, name 15 in `#82B0FF`, `cast on use` 13 muted at the right; the mana bar with its cost line in 13 |
| Text | 15; at most 3 lines on a card with `Spells` or protections, 6 otherwise |
| Foot | `Value` and `Burden`, labels muted, numbers bold |

Colors: text `#F9F9F3`, muted `#A8A49A`, gold `#F6EAB3`, green `#76CC70`, red `#E26054`. Text has a black shadow at 78%, 1 down and right.

**Sections, in this order;** one with nothing to show is left out with its rule: head, main figures, protections, `Ratings`, `Properties`, tags, `Spells`, `Requires`, `Enchantments`, text, foot.

- **Value colors:** a value an enchantment raised is green. `Requires` lines are green when met, red when not. A protection's word is colored by its rating (`Above Average` and better green, `Below Average` and worse red).
- **Rating labels:** `Dmg`, `Dmg Res`, `Crit`, `Crit Dmg`, `Crit Resist`, `CDR`, `Heal Boost`, `Nether Res`, `Life Resist`, `Vitality`.
- **`Enchantments`:** one green line naming what is active, `<n> active` at the right.
- A text too wide for its place is cut with `...`. A text that only repeats the item's name is left out.

### Spell card

![Hover card on a spell row of the Spellbook: Acid Arc I, War Magic, Difficulty, Base Mana, Range and the spell's text](../images/hover_spell.png)

Head with the spell's icon, name and school; `Difficulty`, `Base Mana`, `Target` or `Range`, `Base Duration`; the spell's text. No foot.

## Pieces

| Family | Used for |
|---|---|
| `tooltip` | The card's ground; its own frame is not shown |

The border, rules, plates and bars are drawn by the client.

## Behavior

- **Where:** every item slot (Backpack, pack windows, Shortcut and Auxiliary Menu, loot, vendor, trade, salvage, worn items) and every spell row (Spellbook, [effects window](effects.md)). Macro and function slots keep their [tooltip](tooltip.md).
- **Opens** after the same rest as a tooltip, at the tooltip's place. Takes no clicks; closes on leaving the slot or on any press.
- **An unseen item** shows the head with `Value` and `Burden`, is examined once without opening a window, and fills in when the answer comes.
- **Hold Shift** (item cards): the card stays and the pointer can move onto it. A spell row or the `Enchantments` line under the pointer gets a light band (`#FFECB4` at 13%) and a second window opens at the card's right, or its left with no room: that spell's card, or the `Enchantments` window.

![Shift held on a spell row: the row's light band and the spell's card at the right](../images/hover_shift_spell.png)

![Shift held on the Enchantments line: the Enchantments window with each enchantment's name and a short effect line](../images/hover_shift_enchantments.png)

- **`Enchantments` window:** title bold 17 gold, `<n> active` at the right; each enchantment's name in 15 `#82B0FF`, its effect line in 14 muted (`Mana conversion +80%`).
- Releasing Shift closes the second window, and the card unless the pointer rests on its slot. A held card also closes when the game loses focus or its slot or item goes.
- **To turn off:** `Hover Descriptions` on Settings, Game Play (on by default). Item slots then show a small name tooltip.
- Feature pages: [Hover Descriptions](../../guide/features/hover_descriptions.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/hover_card/`](../../layouts/windows/hover_card/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `item` | [100%](../../layouts/windows/hover_card/item.json), [80%](../../layouts/windows/hover_card/item_80.json), [120%](../../layouts/windows/hover_card/item_120.json) | [80%](../../layouts/windows/hover_card/item_80.png), [100%](../../layouts/windows/hover_card/item_100.png), [120%](../../layouts/windows/hover_card/item_120.png) |
| `spell` | [100%](../../layouts/windows/hover_card/spell.json), [80%](../../layouts/windows/hover_card/spell_80.json), [120%](../../layouts/windows/hover_card/spell_120.json) | [80%](../../layouts/windows/hover_card/spell_80.png), [100%](../../layouts/windows/hover_card/spell_100.png), [120%](../../layouts/windows/hover_card/spell_120.png) |
| `spell_held` | [100%](../../layouts/windows/hover_card/spell_held.json), [80%](../../layouts/windows/hover_card/spell_held_80.json), [120%](../../layouts/windows/hover_card/spell_held_120.json) | [80%](../../layouts/windows/hover_card/spell_held_80.png), [100%](../../layouts/windows/hover_card/spell_held_100.png), [120%](../../layouts/windows/hover_card/spell_held_120.png) |

## From the game

The item's appraised details (properties, spells, requirements, enchantments), the spell table's figures and text, item, spell and protection icons, and a short effect line per enchantment. See [Icons](../../guide/09_game_art.md#icons).
