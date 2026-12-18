# Give Selected and Give All

Two large gems on the Backpack page hand items to another player in one go: `Give Selected` gives the selected items, `Give All` gives every unprotected item in the packs after one question. The receiver is set first with `Select Target`. Player's view: [Give Selected and Give All](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#give-selected-and-give-all).

## Rules

### The target player

1. `Select Target` (the small gem under `Ratings`) is available while a player other than oneself is selected in the world. NPCs, creatures and objects do not count.
2. A click makes that player the target and puts the name in the target name box. Until a target is set, the box reads `Target Player`.
3. The target stays until another one is set, or until another character is in the world; then it is cleared and the box reads `Target Player` again. It is never saved.
4. The target does not follow the world selection: selecting someone else changes nothing until `Select Target` is clicked again.

### When the gems are available

| Gem | Available when |
|---|---|
| `Give Selected` | A target is set, and the selection holds at least one item in a pack (not worn) |
| `Give All` | A target is set |

Both are drawn not available while a series of moves runs (a give, a sort, an Autopack run, a drop of several items). A click while one of the Backpack's questions is open does nothing.

### What each gives

| | `Give Selected` | `Give All` |
|---|---|---|
| Items | The selected items | Every item in the main pack and the side packs |
| Protected items | Given (they were picked by hand) | Left out: items marked protected and items in a protected pack |
| Worn items | Never | Never |
| Side packs and foci | Never | Never |
| Question | None | One, see below |

- **Order:** inventory order: the main pack first, then the side packs as the packs column shows them, each slot after slot. The order in which items were selected does not matter.
- **Amount:** each step gives the whole stack.
- `Give All` with nothing to give (every item protected, or empty packs) does nothing and asks nothing.

### The question (Give All)

- Title `Give All`, text "Give 12 items to Name?" (the number of items counted at the click, and the target's name), buttons `Give` and `Cancel`. Escape is `Cancel`.
- `Give` starts the series only if the target is still the same player. If the target changed while the question was open, nothing is given.

### The series

The gives run as one series, one item at a time:

1. The character walks up to the receiver as for a drop on a creature (to its use radius; 0.6 when the object has none), and the give of the whole stack is sent.
2. The next item is sent only after the answer: the item is gone from the character's inventory. A step gets 12 seconds (three times the usual 4) because of the walk.
3. A step that cannot go is skipped and the series goes on: the receiver is no longer known to the client, the item is gone, or no answer came in time.
4. **Progress:** for a series of more than one item, text at the pointer, "Giving Items: 4 of 23" (the step in progress, counted from 1), with the hourglass. The last text stays until at least 0.3 seconds after the start.
5. **Escape** stops the series: no more steps are sent; it ends when the step in progress is answered.
6. **At the end,** if anything was skipped or not sent, one chat line: "21 of 23 items given." Nothing is printed when every item went.

## What it needs from the client

- The world selection, and whether the selected object is a player and not oneself.
- The object's name and its use radius.
- The character's inventory: main pack, side packs in their order, slots, worn items.
- The protection marks of items and packs ([Protected items and packs](protected_items.md)).
- The server's give request (target, item, amount), and a way to walk the character to a target before it.
- The inventory updates that tell an item left the character.
- A question window, chat lines, and text at the pointer.

## Options and saved state

- No options. The gems are always on the Backpack page while AC++ is on.
- The target player is not saved.

## Edge cases

- **The receiver logs out or leaves the client's view:** steps after that are skipped as the receiver is no longer known; the chat line counts them.
- **The server refuses a give** (the receiver is busy, too far, full): the item stays; with no answer in 12 seconds the step is skipped.
- **An item is moved or used up during the series:** its step is skipped.
- **The selection holds only worn items:** `Give Selected` is not available.
- **Another series is already running:** both gems wait; nothing is queued.

## Windows and pieces

- [Backpack page](../../standards/windows/backpack.md): the target row and the large gems. Layout data: [layouts/windows/backpack/](../../layouts/windows/backpack/).
- [Question window](../../standards/windows/question.md) for the `Give All` question; [tooltip](../../standards/windows/tooltip.md) for the progress text.
- Pieces: `gem_sm_off` with `sym_select_target_sm_off`; `gem_off`, `gem_disabled` with `sym_give_selected_off` and `sym_give_all_off`; `tooltip`.
