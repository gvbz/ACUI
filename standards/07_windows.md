# 7. Windows

## Title line and window buttons

- A framed window has the title bar, 40 high, with the title in gold, bold 17.
- `Close` (×) is on every framed window, 8 from the frame, the same place on all. It hides the window and keeps its state.
- `Pin` is only on the windows whose look changes when pinned: the Shortcut Menu and the plugin bar. The main menu window has `Close` only.
- There is no minimize on framed windows.
- Narrow list windows (examine, effects) are one width: 368 outside.

## Moving and sizing

- **Interface locked (the default):** a window moves and sizes only while the Quick-show key (Left Control) is held.
- **Interface unlocked:** a plain drag on the band at a window's top moves it. A piece with no head moves by its free parts. The vitals and the Compass move from anywhere on their body.
- A window sizes only on the edges its page in section 9 allows.
- Chat windows move and size only while Quick-show is held, locked or not. Without the key every press goes to chat. With it, a drag within 16 of an edge sizes and a drag anywhere else moves.
- Window places are saved per computer, the target window's and the plugin bar's too; the other standing pieces' places, both shortcut menus' included, per character.
- After a scale or screen change, a snapped window follows the window it is snapped to. An unsnapped one keeps its share of the free room on screen.

## Pinning

- Only the Shortcut Menu and the plugin bar can be pinned. A window that holds pages must not be: its tabs would be hidden, and with them the way to the settings.
- Pinned, a window's head and window buttons are hidden and its content stays exactly where it was. It cannot be moved or sized.
- Quick-show shows the head again around the unmoved body. Its key command, `Quick-Show Pinned Windows (Hold)`, always has a key ([Settings and keys](../guide/features/settings_and_keys.md#keybinds)): without one, a pinned window could not be unpinned.
- A pinned window sits flush against a screen edge or a snapped window, with no gap.
- **Shortcut Menu, pinned:** slots only, with no border and no ground. The page arrows and page number stay in place. `Shortcut Menu Opacity` has no effect.
- Every slot of a pinned menu blocks the world behind it, and so does the gap between slots. The unseen band around them lets presses through to the world.

## Snapping

- A window snaps to other windows and to the screen edges within 8, frames meeting with no gap. Holding Shift skips it.
- `Snap Windows` turns it off; it is on by default.
- Snapped windows do not move together. Slot windows do not snap while they are sized.

## Stacking and Escape

- A press brings a window to the front. Each window is drawn whole above the one under it.
- Escape first ends a pending use and closes a small pop-up: an open menu or list, a slot area's selection, a text being written. Then it closes the window opened last, then the one before.
- Escape always closes a main menu window when its turn comes. It never closes a pinned window or the main pack's window.
- With nothing left to close, Escape clears the selected object, then opens the `Game Play` page of Settings.

## Question windows

- The accepting button is at the left, the canceling button at the right.
- Escape answers `No` or `Cancel`.
- A question window is always solid, 400 wide inside, with 16 padding above and below and 18 at the sides.
- A question's open state ends however its window closes.
- Asked first: anything that destroys, spends or cannot be undone (deleting, abandoning, giving everything, logging off, clearing all rules, buying a house). Not asked: routine actions (raising a skill, giving the selected items, moving a pack's contents).

## Mouse look

Windows that need the cursor end mouse look when they open: vendor, trade, loot, salvage, chess, barber. Examine does not. Mouse look comes back on close only if it was toggled on.

## Hide UI

One key command hides everything drawn over the world, for clean screenshots, and the same command shows it again. Nothing is closed or changed while hidden. The game keys still act; keys that open or change a window do nothing.

## Performance

The interface must not cost frame rate. No window builds its contents again on every frame, or while it is being sized.
