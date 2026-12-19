# Global Inventory

Every character's items, saved on this computer as each one plays, in one searchable list with full item details. The list covers all saved characters of the current server, including the character's own house storage, and shows any item's hover card even when another character carries it. Player's view: [Global Inventory](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#global-inventory).

## Rules

### What is collected

Runs while the character is in the world, AC++ is on and `Enable Global Inventory` is on. Nothing is collected for other characters until they log in.

1. **At login** (or when the option is turned on again) the character's saved items are read, then the packs and worn items are compared with them.
2. **On every inventory change** the client reports (an item added, removed, moved, worn, a stack size changed), at most every 0.5 seconds, the main pack, the side packs and the worn items are compared again:
   - a new item is added; an item gone is removed;
   - a changed stack size or place is updated, with no appraisal;
   - a changed name, icon, overlay, underlay or material marks the item as changed: its old details stay until it is appraised again;
   - a new stack of an item already appraised (same weenie class and name, a stackable item: a split, or a stack picked up beside one) takes that item's details, with no appraisal.
3. **Never saved:** side packs and foci themselves (their contents are).
4. **Per item** the store keeps: object id, name with its material in front (as "Gold Ring"; the server's name when it already starts with the material), object class, weenie class, icon, overlay, underlay, material, stack size, place (pack, worn with its slot, or storage), when it was last seen, what the client knows without an appraisal (equip places, coverage, icon effects, item type, uses and their maximum, salvage workmanship, largest stack) and, once appraised, the whole appraisal (every property, spells in order with names, armor levels, ratings, weapon profile, inscription, and which values enchantments raised or lowered).

### Which items are appraised

| Items | Details |
|---|---|
| Aetheria (named "Aetheria", or wearable in a sigil slot) and rares (the rare underlay) | Appraised, whatever their class |
| Salvage, spell components, food, money, trade notes, plants, Ust, bundles | Saved from what the client has; never appraised |
| Stackable missile ammunition | Saved; never appraised; never listed |
| Misc items other than summoning essences, aetheria and Foolproof salvage | Saved; never appraised; listed only once examined by hand |
| Everything else | Appraised once |

- **Any** appraisal reply for an item of the store fills its details, a hand examine's too.
- **Pace:** quiet requests (no window opens, nothing prints), one a second, worn items first, then the store's order. The next is not sent while one waits; a try with no reply in 6 seconds is spent. Three tries an item at most; a changed item gets three new tries.
- **Other quiet appraisals of the client go first** (ratings, Recharge Equipment, recovery, hover cards): the store's next request waits until 1 second after the last moment one of them was out. One out for more than 10 seconds is no longer waited for.
- `Appraise Items Automatically` off: no requests go; the store still follows the inventory.

### House storage

With `Search Containers While Open` on, the character's **own** house storage is saved while it is open (turned off, nothing more is saved; storages saved earlier stay):

1. Only a house storage whose house owner is this character. A chest in the world, a corpse, a vendor, another player's or an allegiance mansion's storage, or an unowned house's storage is not saved.
2. Its contents are saved under the storage's name once every item's description has come, or 3 seconds after opening with what is known. A pack inside it adds its items too, one level deep.
3. The first save of an opening replaces what was saved for that storage before; items still there keep their details. While it stays open, the contents are looked at every 0.5 seconds and saved again when they change.
4. Its items are appraised after the character's own, four a second (one every 0.25 seconds). A refusal, or a reply later than 2 seconds, drops that opening to one a second.

### The store

One record per character and server, on this computer, with a version number. Another server's characters are never shown. **Saving:** 10 seconds after a change (and not sooner than 10 seconds after the last save), in the background; at once at logout, when the option goes off, and when the client quits. Another character's record is read in the background when the window needs it and again when its saved copy changes.

### The `Global Inventory` tab

**Rows:** the items of every saved character of the server (packs, worn, storages), one row per item; at most 5,000 shown rows (the first 5,000 in the sort's order). Each row: the item's icon, then six columns. A row with no details yet (an item still to appraise) shows only name and type, drawn in the not-available ink (#7D7A73).

| Column | Holds |
|---|---|
| `Character` | The name; "Name (worn)" for a worn item; "Name (Storage name)" for an item in a storage |
| `Item Name` | The name with its material, and "(12)" for a stack of more than one |
| `Type` | The slot or kind; for a weapon also its element; for an essence its summoning kind |
| `Effect` | Weapons: imbues. Cloaks: their proc. Armor, clothing, jewelry: set. Salvage: the tinkering skill |
| `Info` | Weapons: their figures. Salvage: "Work 7.25". Kits, mana stones, summons: their figures. Armor, clothing, jewelry, cloaks, aetheria: ratings |
| `Details` | Weapons: cantrips. Armor, clothing, jewelry, rares: spells. Cloaks and aetheria: level and set. Salvage: what it is used for. Others: the item's text. Then slayer, wield requirement, tinkers and weapon extras where they apply |


**Categories,** shown as `Weapons`, `Armor`, `Clothing`, `Jewelry`, `Cloaks`, `Summons`, `Aetheria`, `Salvage`, `Others`. Each item is in exactly one, tested in the table's order. One at a time: a click checks one and unchecks the others; a click on the checked one shows all. A change of category clears the finer boxes.

| Box | Items, tested in this order |
|---|---|
| `Weapons` | Melee weapons, missile weapons except stackable ammunition, wands, staves and orbs |
| `Clothing` | Clothing with no armor level that can go in the shirt or pants slot |
| `Armor` | Armor, and clothing that is not a cloak or the above |
| `Jewelry` | Jewelry |
| `Cloaks` | Clothing worn only in the cloak slot |
| `Summons` | Misc items with a maximum of 50 uses whose name ends in "Essence" or holds "Essence (" |
| `Aetheria` | Named "Aetheria", or wearable in a sigil slot |
| `Salvage` | Salvage, and items named "... Foolproof" |
| `Others` | Everything else |

**Finer boxes** of the checked category, one row per group. A group with boxes checked passes items with any of them; every group with a checked box must pass.

| Category | Groups |
|---|---|
| `Weapons` | Weapon type: `HW`, `FW`, `LW`, `2H`, `Bow`, `XBow`, `TW`, `War`, `Void`, `Other`. Element: `Bludge`, `Pierce`, `Slash`, `Lightning`, `Acid`, `Fire`, `Cold`, `Nether` |
| `Armor` | Body part: `Head`, `Chest`, `Abdomen`, `UArm`, `LArm`, `Hands`, `ULeg`, `LLeg`, `Feet`. Set: `No Set`, `Adept`, `Defender`, `Dexterous`, `Hearty`, `Wise`, `Other` |
| `Clothing` | `Shirt`, `Pants`. `Full coverage`, `Partial coverage` |
| `Jewelry` | `Necklace`, `Trinket`, `Bracelet`, `Ring`. `Imbued`, `Not Imbued` |
| `Cloaks` | Level `1` to `5`, `Other`. Proc: `-200`, `CiS`, `Melee`, `Missile`, `Magic`, `AoE`, `Other` |
| `Summons` | `Naturalist`, `Necromancer`, `Primalist`, `Other` |
| `Aetheria` | Level `1` to `5`. Color `Blue`, `Yellow`, `Red`. Set `Defense`, `Destruction`, `Fury`, `Growth`, `Vigor`. Surge `Affliction`, `Destruction Surge`, `Festering`, `Protection`, `Regeneration` |
| `Salvage` | `Iron`, `Granite`, `Mahogany`, `Green Garnet`, `Velvet`, `Brass`, `Steel`, `Rends`, `Imbues`, `Other` |
| `Others` | `Alchemy`, `Component`, `Cooking`, `Food`, `Gem`, `HealingKit`, `Key`, `Lockpick`, `ManaStone`, `Misc`, `Rare`, `Other` |

**`Doubles`** keeps items with a doubled cantrip. Weapons: two Legendary of Blood Thirst, Defender, Heart Seeker, Spirit Drinker; with no Legendary of those, two Epic. Other items, counted in the row's whole text: Legendary twice; with one Legendary, no; else Epic twice; with one Epic, no; else Major twice. **`Worn`** adds worn items; off, they are left out.

**`Filter`** (at most 200 characters), matched without case against the row's name, type, effect, info, details and character:

1. Words are split at spaces; every word must appear.
2. Words in double quotes must appear as written. A quote left open shows "Close the quoted search phrase." in place of the count and lists nothing.
3. Legendary, Epic, Major or Minor followed by another word is taken as one phrase ("legendary defender").
4. A word followed by \*2 (as defender\*2) needs the word at least twice; any whole number above 0 works in place of 2.
5. The count at the right of the filter row: "1,284 items on 4 characters" when every row passes, else "7 of 1,284 items". The total counts every row, worn ones too.

**Sorting:** a click on a head sorts by that column ascending; another click on it reverses. With weapons in the list, `Info` instead cycles four descending sorts: how far the weapon's damage is over the usual maximum for its kind (not shown for worn weapons), attack bonus, melee defense bonus, workmanship. For `Type`, `Effect`, `Info` and `Details`, rows with that column empty go last; for `Effect`, `Info` and `Details` rows are also grouped by category in the order weapons, armor, jewelry, cloaks, summons, aetheria, salvage, clothing, others. A descending sort reverses each group and keeps the groups in order. Rows with equal values go by name, then character (the `Character` sort: by character, then name). The starting sort, which `Reset` puts back, is `Character` ascending, A to Z. A saved sort is kept.

**`Reset`** clears the filter, every box and the sort. **`Export JSON`** (available with rows shown) writes the shown rows to a new file named after the server and the time, and names the file in chat: "Global Inventory: 7 items exported to ..." Each entry: character, worn, name, type, effect, info, details, description.

**Hovering a row** shows the item's [hover card](hover_descriptions.md). This character's carried item shows the same card as its slot (and may be appraised); any other row's card is made from the saved record and never asks the server.

**A click on a row** marks it selected and prints the item's description in chat, with " (Last on Name)" for another character's item. Lines are split at ", " into pieces of at most 480 characters, three lines at most. When this character carries the item (not in a storage), it is also selected on the Backpack page and in the world.

### The `Characters` tab

- One line per saved character of the server, by name: `Character`, `Items` (packs, worn and storages), `Updated`. `Updated` reads `Now` for the character logged in; for another, `Imported` until it logs in, else the time since its last change: `Now` under 2 minutes, "12 min ago" under 2 hours, "3 h ago" under 2 days, then "2 days ago".
- `Remove` removes the selected character's saved items after the question "Remove Name's Saved Items?" with `Remove` and `Cancel`. Not available for the character logged in, or while the question is open.

### The `Settings` tab

- `Appraise Items Automatically` and `Search Containers While Open`, above. `Import VGI Database...`: a file picker for the database of the Virindi Global Inventory plugin (the older plugin framework's inventory tool). Available with a character logged in and no import running. Only characters of the current server (compared without case) are taken; the character logged in and characters already saved are skipped. Each imported character is saved and marked `Imported` until it logs in. One chat line: "Global Inventory: 3 characters and 812 items imported, 1 characters skipped.", or "Global Inventory: the import failed: ..." with the reason.

## What it needs from the client

- The inventory with its change events: main pack, side packs, worn items with their slots, and per item the values listed above.
- Quiet appraisal requests and every appraisal reply (success or refusal) with the full property lists, spells, armor levels, ratings and weapon profile; the spell names from the game's spell table.
- A way to know which other quiet appraisals are out.
- The open outside container, its contents, its weenie class and its house owner (for house storage).
- The server and character names, a file store on this computer, background reading and writing.
- Selection of a carried item in the world, chat lines, a file picker, a question window.
- The column texts and the chat description follow the rules of an existing inventory plugin for this game; a client can show its own texts in the same columns. The import reads another tool's database format; a client that does not need it can leave the button out.

## Options and saved state

| Option | Default | Saved |
|---|---|---|
| `Enable Global Inventory` (Settings, Game Play, under User Interface Options) | On | Per computer |
| `Appraise Items Automatically` | On | Per computer |
| `Search Containers While Open` | On | Per computer |

- `Enable Global Inventory` off: collection stops (pending changes saved at once), the window closes and the gem is drawn not available.
- The filter text, category, finer boxes, `Doubles`, `Worn`, the sort and the last tab are saved per computer, shared by all characters. The window's place and size are saved per computer.
- Key command `Global Inventory` opens and closes the window; no key at first.

## Edge cases

- **An item whose description has not come yet** is not saved until the next change.
- **The server refuses an appraisal,** or never answers: three tries, then the item stays without details (a grey row).
- **A character is removed** while its record is in the list: its rows go at once.
- **Changing character or server** clears the list and the selection and starts again from the new character's record.

## Windows and pieces

- [Global Inventory window](../../standards/windows/global_inventory.md): sizes, tabs, columns, boxes. Layout data: [layouts/windows/global_inventory/](../../layouts/windows/global_inventory/).
- [Backpack page](../../standards/windows/backpack.md): the pyreal gem. [Hover card](../../standards/windows/hover_card.md). [Question window](../../standards/windows/question.md).
- Pieces: `gem_off`, `gem_on`, `gem_disabled` with `sym_sell_all_off`, `sym_sell_all_on`; `tab_section_ready`, `tab_section_selected`, `tab_line`, `list_box`, `row_ready`, `row_selected`, `check_off`, `check_on`, `input`, `button_red`, `tooltip`.
