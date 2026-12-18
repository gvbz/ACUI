# Auto Combine and Recharge Equipment

Two switches on the Backpack page's `Ratings` line that tidy the packs and keep worn items charged without a click. `Auto Combine` joins partial stacks of the same item and combines partial bags of salvage. `Recharge Equipment` uses a charged mana stone on the character when a worn item runs low on mana. Player's view: [Auto Combine and Recharge Equipment](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#auto-combine-and-recharge-equipment).

## Rules

### The look

1. While at least one switch is on, the client looks at the packs at most every 0.5 seconds.
2. Each look first asks the idle rule (below). If it says wait, nothing is sent.
3. Otherwise **one action** goes per look: `Auto Combine` first; `Recharge Equipment` only when `Auto Combine` sent nothing.
4. After an action, the next action waits for the server's answer to it, and for 0.5 seconds after it was sent. The answer is checked every 0.1 seconds.
5. An action with no answer in its time (4 seconds for a join or a salvage combine, 10 seconds for a stone's use) counts as refused.
6. **A refused action** leaves its items alone for 30 seconds.

### The idle rule

Both switches wait, in this order of reasons, while:

| Wait | Case |
|---|---|
| Not in the world | The character is not in the world (logging in or out) |
| Drag | An item is being dragged, in AC++ or in the game's own windows |
| Use pending | The cursor is using an item on a target, or the server is still working on a use |
| Series | A series of moves runs: a sort, a give, an Autopack run, a drop of several items, purchases |
| Vendor, trade, salvage | That window is open |
| Split | The split-stack box is open |
| Recovery | A [recovery](recovery.md) function acts or waits for its turn; it comes first |

While the idle rule waits, `Recharge Equipment` still sends its quiet appraisals (they act on nothing), except out of the world.

### What is never touched

- Worn items, items marked protected, and items in a protected pack ([Protected items and packs](protected_items.md)).
- Items offered in the sell list, the trade or the salvage window's queue.
- The Ust is a tool, not an item acted on: one in a protected pack is used too.

### Auto Combine: stacks

1. Two partial stacks of the same item (the same weenie class, both stackable, each below its maximum stack size) are joined.
2. **Taking order:** the side packs in the packs column's order, then the main pack; inside a pack, slot after slot.
3. The first partial stack of an item in that order takes the next one found: a stack in a side pack takes one from the main pack.
4. The join moves as much of the source stack as fits into the taking stack. What does not fit stays where it is; the taking stack goes on taking at later looks until it is full.
5. A full stack is never touched. Salvage bags are not stacks.
6. **Answer:** the source stack is gone or smaller. A failure message from the server for either item is a refusal.

### Auto Combine: salvage

1. Only when no stack join was sent in this look.
2. Needs a Ust in the packs; with none, salvage is left alone.
3. Two bags of the same material and the same workmanship number, each holding fewer than 100 units, are combined. The workmanship number is the bag's workmanship rounded to a whole number, as the examine text names it. A bag whose workmanship is not known is left out.
4. The first such bag in the taking order takes the next one found.
5. It sends the same request as the salvage window's salvage button with the Ust and the two bags; no window opens.
6. **Answer:** a bag is gone or its units changed.

### Recharge Equipment

1. **Mana of worn items** comes from quiet appraisals (no window opens, nothing prints):
   - every worn item once when the switch is turned on, and again whenever what is worn changes;
   - each worn item that holds mana again after 60 seconds;
   - each again after a stone was used (the values are old then).
   - One appraisal per look. A reply that does not come in 10 seconds is given up; an item that never answers counts as holding no mana.
2. While a worn item's mana is not known, or is older than the last use and its new appraisal is still to come, nothing is decided.
3. **Low:** a worn item is low when its mana is under 20% of its maximum (five times its mana is less than its maximum).
4. No worn item low: nothing.
5. A worn item low and the character attacking (an attack charging, sent, repeating, or in progress on the server): wait.
6. **Stones:** mana stones in the packs whose icon shows the charged glow, not protected, not offered, not refused in the last 30 seconds. A stone whose mana is not known is appraised first; one that does not answer in 10 seconds, or holds no mana, is left out.
7. **Use:** the charged stone with the **least** mana above 0 is used on the character. Empty stones are never filled by this.
8. **Answer:** the server's use-done message; an error in it is a refusal. The answer is waited for 10 seconds; after 1 second without it the cursor shows the hourglass until it comes.
9. **No charged stone:** the notice `No Charged Mana Stone Available in Inventory` at the top of the screen, once. It shows again only after a charged stone was in the packs in between.

## What it needs from the client

- The inventory: packs in column order, slots, each item's weenie class, stack size and maximum stack size, item type, material, units and workmanship of salvage, icon effects.
- The protection marks of items and packs, and which items are in the sell list, the trade or the salvage queue.
- The server's merge-stack request, the salvage-combine request (the Ust with two bags), and use-with-target.
- The inventory failure messages, and the use-done message with its error.
- An appraisal request whose reply opens no window and prints nothing, and the reply's current and maximum mana.
- Whether a drag, a use, a vendor, trade or salvage window, or the split box is open, and the character's combat state.
- A notice line at the top of the screen.

## Options and saved state

| Option | Default | Saved |
|---|---|---|
| `Auto Combine` | Off | Per character, on this computer |
| `Recharge Equipment` | Off | Per character, on this computer |

- Both act at once. Turning `Recharge Equipment` on appraises every worn item; turning either on makes the next look happen at once.
- Nothing of the running state (refused items, appraisal times, the notice shown) is saved; a change of character starts with nothing kept.

## Edge cases

- **A stack does not fit:** the rest stays; the taking stack takes more later.
- **The server refuses a join or a combine,** or does not answer: those items are left for 30 seconds, then tried again.
- **The only Ust is protected or in a protected pack:** it is still used; the bags must not be protected.
- **Several worn items are low:** each use takes the stone with the least mana; looks go on until no item is low or no charged stone is left.
- **A drag, a sort or a vendor window starts** while an action waits: the answer is still taken; the next action waits for the idle rule.
- **The character logs out:** nothing is sent; the state starts fresh on the next character.

## Windows and pieces

- [Backpack page](../../standards/windows/backpack.md): the `Ratings` heading and its two small gems. Layout data: [layouts/windows/backpack/](../../layouts/windows/backpack/).
- Pieces: `gem_sm_off`, `gem_sm_on` with `sym_auto_combine_sm_off`, `sym_auto_combine_sm_on`, `sym_recharge_equipment_sm_off`, `sym_recharge_equipment_sm_on`.
