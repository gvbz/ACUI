# 6. Slots

## The grid

- A slot is 40, with 2 between slots. One grid is shared by the main pack's window, the Shortcut Menu and the Auxiliary Menu.
- Eight slots across make 350 with the window's padding. An 8-slot pack window, the target window (350 by 69) and the Auxiliary Menu are the same width at every scale.
- Slot windows size by whole slots.

## Slot pieces

| Family | Use | States |
|---|---|---|
| `slot_empty` | A slot with nothing in it | ready, hover, held |
| `slot_filled` | A slot with an item | ready, hover, held |
| `slot_equip` | An equipment slot | ready, hover, held |
| `slot_selected` | Drawn in place of the slot piece for a selected slot | |
| `slot_drop` | Drawn in place of the slot piece for the slot a dragged item would land in | |

The pictures are 68 at 100% for a 40 slot: 14 of clear padding on every side. `slot_selected` and `slot_drop` are whole slots with their own ground, so the icon is drawn on them; the drop look wins over the selected one.

## Marks

Small pieces drawn on a slot: `mark_protected`, `mark_autocast`, `mark_autocast_paused`, `mark_buff_idle`, and `mark_spirit` (in `assets/game/`). A protected item shows `mark_protected`, 12, at the icon's bottom left, 2 in from the slot's edge, over the icon and under the count. Counts and key labels are text (section 3).

## What goes in a slot

The item's or spell's icon comes from the user's game files, with the game's own underlay, overlay and effects. It fills the inside of the slot's 2 px border: 36 by 36 in a 40 slot. ACUI has no icons. An empty equipment slot shows the game's own empty-slot picture. No placeholders are drawn.

## Selection

On the Backpack page and in the main pack's window, as file lists in Windows:

- A click selects one item. Ctrl and click adds or removes one. Shift and click selects a range.
- One selection covers the page and the main pack's window. A click on an empty place clears it.
- The loot window also allows several. The vendor, trade and salvage windows do not.

## A pending use

While the cursor is using an item on another (a mana stone, salvage), a click on an item is the target of that use and never a selection: no selection frame, no drag, no double click. A right click cancels the use and then opens the item's menu.

## Dragging

A slot's drag belongs to the slot, not to the window. Several selected items dragged into a selling, trade or salvage area all go in.
