# 8. Slots

## The grid

Slots are 40 with 2 between them. Eight across, with the pack window's padding, make 350: the width shared by an 8-slot pack window, the target window and the Auxiliary Menu.

## Layers of one slot

Draw from the bottom up:

1. **The slot piece:** from the `slot_empty`, `slot_filled` or `slot_equip` family, in its ready, hover or held look; `slot_drop` in its place while a dragged item would land there, else `slot_selected` while the slot is selected. The picture is 68 for a 40 slot; center it, overhanging by 14.
2. **The item's underlay,** from the game files, if the item type has one.
3. **The icon,** from the game files, with its overlay and effect, filling the inside of the slot's 2 px border: 36 by 36 in a 40 slot.
4. **Marks:** `mark_protected`, 12, at the icon's bottom left, 2 in from the slot's edge; `mark_autocast` and the others on Shortcut Menu slots.
5. **Text:** the stack count, in `count` style, and the key label.
6. **A shade** on a Shortcut Menu slot whose action cannot be used now, for example out of range.

Steps 2 and 3 are one composited icon in the game's own format; most clients already have a function for it.

## Empty slots

An empty pack slot shows `slot_empty`. An empty equipment slot shows the game's own empty-slot picture for that place (section 9). Draw no placeholder of your own.

## Selection

Click selects one; Ctrl and click adds or removes; Shift and click selects a range; a click on an empty place clears. One selection covers the Backpack page and the main pack's window.

## Dragging

- A drag starts from the slot, not the window.
- While dragging, the slot under the pointer shows `slot_drop`.
- Releasing outside every slot drops the item to the world, as the game does.
- While an item is being used on another, a click is that use's target and never a selection or a drag.

## Shortcut slots

A Shortcut Menu slot holds an item, a spell, a macro or a function. It draws the same layers, plus a key label, a count of uses left where that applies, and a running mark while a macro or function runs. A pinned menu draws the slots only, with no ground.
