# Vendor, trade, salvage, loot and examine

The windows the game opens for a vendor, a trade, an Ust, a corpse or chest, an examined object and a question from the server, drawn in AC++'s look. They keep the game's own rules: what can be bought, sold, offered, salvaged or picked up, and every refusal and message, are the game's. AC++ adds drops of several items or a whole pack, a right-click `Examine` on every item, `Loot All`, `Loot Selected` and `Move to Pack`, an amount box for items sold in quantity, and an examine window that follows the selection. Player's view: [Vendor, trade and loot](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#vendor-trade-and-loot), [Vendor](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#vendor), [Trade](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#trade), [Salvage](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#salvage), [Loot](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#loot), [Examine](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#examine).

## Rules

### Shared by the vendor, trade, salvage and loot windows

- Each opens when the game opens its own panel (every way the game opens it) and closes when the game closes it (walking too far away, the server, another of them opening over it). The client's vendor, trade, salvage and container state stays the only state; the window reads it and calls the client's own steps.
- Close and Escape are the game's own close: the vendor, trade and loot windows tell the server; the salvage window sends nothing, as the game.
- **Too far away,** looked at once a second, from edge to edge of the character and the object:

| Window | Closes beyond |
|---|---|
| Loot, vendor | The object's own use range, as it was when the window opened, with no slack |
| Trade | 5 m from the other player |
| [House](house_barber_chess.md) | 9 m from the crystal |

- These windows also close when their object is gone from the world. The salvage window has no distance.
- Mouse look: when the first of the vendor, trade, salvage, loot, [house, barber or chess](house_barber_chess.md) windows opens, mouse look ends and the cursor shows. When the last of them closes, mouse look comes back only if it had been toggled on (not if it was held).
- A vendor or trade opening while the loot window is open: the client tells the server it no longer views that container. A loot window opening during a trade: the client tells the server the trade is closed.
- Drops come from the Backpack page, a pack window or the main pack's window, and count anywhere on the vendor, trade or salvage window:

| What is dropped | Vendor | Trade | Salvage |
|---|---|---|---|
| One item | The game's own drop | The game's own drop | The game's own drop |
| Several selected items | Added to the sell list one at a time | Offered one at a time | Added one at a time |
| A side pack with no protected item | The game's add of the whole pack, one step | Its items one at a time | The game's add of the whole pack, one step |
| A side pack holding a protected item | Its other items one at a time | Its other items one at a time | Its other items one at a time |

- Several items go in one at a time, in their order; each add is checked by the game's own rule as it is made.
- Items on the sell list, on the player's side of the trade or in the salvage window show the game's offered mark on their icons in the Backpack and pack windows.
- An item offered in the trade cannot be moved: the game's message `Remove that item from the trade before moving it.` shows.
- A right click on an item in the vendor, trade or salvage window opens a menu with `Examine`.

### Vendor

- Tabs `Items`, `Buying`, `Selling`. A click selects an item; it also becomes the game's selection.
- `Items` shows the vendor's stock in the category chosen in the drop-down, which lists only the categories in stock, in the game's order.

| Tab | Buttons (available when) |
|---|---|
| `Items` | `Buy`, `Add to List` (an item of the stock is selected) |
| `Buying` | `Clear Item` (a row of the list is selected), `Clear List`, `Buy`, `Buy All` (the list has a row) |
| `Selling` | `Clear Item` (a row is selected), `Clear List`, `Sell`, `Sell All` (the list has a row) |

- `Items`: the selected item's name, and under it its price for the amount chosen (1 when none): costs 608p (you have 2,147,483,647p), the numbers green. A vendor that takes another currency: This item costs X Name. You have N, with the currency's own name. The price is the client's vendor price for that item, amount and vendor rate.
- The amount box: opens only on a click on an `Items` item that can be bought in more than one. It starts at the game's amount for the selection and stops at its limit (at least 1). `Buy`, `Add to List` and a double click use its amount and close it. Its own close box closes it too; it stays closed for that item until the item is clicked again. It never opens on `Buying` or `Selling`, when the window opens, or on coming back to `Items`. It follows its item's slot and hides while the slot is scrolled out of view.
- Double click: on `Items` buys the item at the amount; on `Buying` buys that row; on `Selling` takes the row off the list.
- `Buying`: `Buy` buys the selected row's whole amount (with no row selected, the first row). With an `Items` item selected that is not on the list, `Buy` buys nothing and the first line reads `That item is not in the buying list.` until the selection, the tab or another button changes. `Buy All` buys the list. To change an amount, clear the row and add the item again.
- `Selling`: dropped items go on the list; nothing is sold yet. `Sell` sells the selected row (nothing without one); `Sell All` sells the list. A sell row dragged out of the window and let go elsewhere is taken off the list; the item stays where it is.
- The two lines on `Buying` and `Selling`, numbers green:

| Tab | First line | Second line |
|---|---|---|
| `Buying` | Buying N items worth X Pyreals. (N: the amounts added up; X at the vendor's sell rate) | You have N Pyreals. (the funds the vendor takes) |
| `Selling` | Selling N items worth X Pyreals. (N: the rows; X at the vendor's buy rate) | You have N Pyreals. (the pyreals carried) |

- For a vendor that takes another currency, `Buying` names that currency; a sale is always paid in pyreals.
- The item row keeps its scroll place when the funds or a list change.

### Trade

- The other player's name and `Total Items:` at the left, `You` and yours at the right; each side's row shows its offered items.
- Your Trade arrow is a button. Pressed after you accepted, it takes the accept back. Otherwise it accepts, but only when either side holds an item. While a stack split for the trade waits, it does nothing but show `Please wait for the stack to finish splitting.`
- Each arrow is grey while its side has not accepted and green once it has (#605E5A and #46AA50). The other player's arrow only shows.
- `Clear All` asks the server to reset the trade; the server empties both sides.
- Close or Escape ends the trade.

### Salvage

- Opens when the player uses an Ust. A red `Warning:` line says the items will be destroyed.
- What can be added is the game's rule: owned items only, not the Ust itself, nothing twice, a pack adds each of its contents that qualifies (with the line "Adding contents of" and the pack's name), and one material only unless the character option `Salvage Multiple Materials at Once` is on. A refused add shows `That item cannot be added to salvage. Check its material, retained status, and ownership.`
- A click selects. A double click, or a drag out of the window, takes an item out. With the row emptied the material is free again.
- In this client a Decal plugin can also open this window, add items and salvage them. It does not know AC++'s [protected items](protected_items.md).
- `Salvage` is available only while the row holds an item. It sends the salvage request for every item, last added first, and empties the row. The results arrive as chat lines.

### Loot

- One window for a corpse or chest. Closing it tells the server the container is no longer viewed.
- The top row: the container's own slot, then its side packs. The places are the larger of its pack count and its pack capacity (a negative capacity counts as its packs and one more); packs first, the rest empty. A click on a place shows that pack's items and clears the selection.
- The item row: the shown pack's items without its side packs, in slots up to the larger of its capacity (1 to 120) and its item count.
- The width sizes by whole slots of 42, never narrower than it opens; each slot wider shows one more pack place. The wheel over the top row moves it one place a notch (when there are more places than fit); elsewhere it moves the item row three slots a notch.
- Selection as on the Backpack page (a click, Ctrl, Shift; see [Slots](../08_slots.md#selection)). A plain press on an unselected item selects it at once, so a drag carries it. Items that leave the row leave the selection.
- A double click picks the item up by the game's rule: onto a stack it joins, else to the end of a pack with room.
- Right click: the item becomes the only selection unless it is already selected. The menu:

| Row | Available | Does |
|---|---|---|
| `Examine` | Always | Examines the right-clicked item |
| `Loot Selected` | Something is selected | Picks up the selection, in row order, by the double click's rule |
| `Loot All` | The row has items | Picks up every item of the pack shown |
| `Move to Pack` | Something is selected and the character has a pack | A submenu: `Main pack`, then each side pack by name (no foci). Moves the selection to the end of that pack, never joining a stack |

- Several items go one after another, each after the server's answer. A refusal stops the series and the server's message shows.
- Drags out go to the Backpack page, a pack window or the main pack's window. Drops in: onto a side pack's place go into that pack, onto the container's slot into the container, onto the item row into the pack shown; several items move one at a time to its end. A side pack dropped in: an empty one moves itself (when there is room); a full one moves its items but the protected ones.
- No tooltip on the container's slot or on an empty pack place.

### Examine

- One window for an item, a spell, a player and a creature. Its content is the game's appraisal text, in the game's order and colors; a player's or creature's 3D model stands behind its rows.
- It shows the server's answer to an appraisal the player asked for: `Examine` in any right-click menu, the target window's magnifying glass, or the `Examine Selected Object` key. `Examine` on a spell (the Spellbook's menu) shows the spell from the game files, with no server request.
- Only the answer to the latest request, for the object asked about, is shown. After the player closes the window, answers to requests made before the close are not shown. Appraisals AC++ makes for itself (its own ratings rows, Recharge Equipment) never open it.
- While open it follows the selection: a new object shows its name and `Waiting for the server's appraisal...`, and the appraisal is asked for. Selecting the same object again changes nothing. A cleared selection leaves the window open, showing what it showed.
- The glass or the key, while the window shows the selected object, closes it.
- It does not end mouse look.
- Only its bottom edge sizes it. One height serves every kind and is saved; the width does not change.
- Inscription: an item that can carry one (the game's inscribable flag, or an inscription already there) shows an area at the bottom; the rows and text above it scroll, it does not.
  - The player may write when the item is theirs (in a pack, nested packs included, or worn), it is inscribable, and it has no scribe yet or the scribe is this character or the scribe's account is this account. Then an empty area shows `<Inscribe Here>`; otherwise the area is read only.
  - Up to 300 characters. Enter starts a new line. Ctrl+Enter, Tab or a click elsewhere saves; Escape cancels the writing, puts the old text back and leaves the window open.
  - Saving unchanged text sends nothing. Otherwise the client sends the new inscription, shows it with this character as the scribe (no scribe when emptied), and asks for the appraisal again.
  - Writing still open when another object is shown or the window closes is saved first.
  - A signed inscription shows --Name under the area at its right.

### Questions from the server

- Shown in AC++'s question window: the server's yes-or-no confirmations (`Yes`, `No`), its messages (`OK`), the client's mana stone question when a stone is used on an item (Are you sure you want to attempt to destroy your Name and drain its mana into this stone?, `Yes`, `No`), and the [house](house_barber_chess.md) questions.
- One question at a time. A confirmation goes before a message; a message shown is taken down and comes back after it. The mana stone question stays until answered.
- While the client's own question is open, the server's waits. The mana stone question cannot wait: it is answered `No`, and the player uses the stone again.
- A confirmation answered elsewhere, or withdrawn by the server, closes the window.
- Escape and the close button answer the cancelling button. The accepting button is at the left, the cancelling one at the right. A layer covers the screen: no click reaches the windows behind, and outside the window the camera's mouse buttons still reach the game.

## What it needs from the client

- The client's vendor model: the open vendor, its stock and categories, the buying and selling lists, the selection and its amount and limit, the vendor's sell and buy rates, its currency, the player's funds and pyreals, and its buy, sell, add and clear steps with their refusals and messages.
- The trade state: the partner, both sides' items, both accept flags, and the accept, decline, reset and close messages.
- The salvage queue with its add rule, and the salvage request.
- The open container, its side packs and their items, the pickup rule (stack to join, pack with room), and the move, merge and close messages, each with the server's answer or refusal.
- Appraisal requests and answers with their text, the selection change, the spell data from the game files, the set-inscription message, and the character's and account's names.
- The server's confirmation and message queues and their answers.
- The Backpack's drag, selection and protected-item rules ([Packs](packs.md), [Protected items and packs](protected_items.md)).

## Options and saved state

- No options. The examine window's height, one for every kind, is kept with the window's place, per computer, as every window's place is.

## Edge cases

- A split is waiting: the game's `Please wait for the stack to finish splitting.` shows for the trade arrow and for selling.
- A sell row whose stack changed: the game's message `A stack has changed. Clear it from the sell list and add it again.` shows on `Sell`.
- A loot series meets a full pack or a refusal: it stops at that item; the items before stay moved.
- The salvage window's Ust leaves the player's inventory: `Salvage` closes the window instead.
- Turning AC++ on or off waits, with a notice, while a vendor, trade, loot or salvage window is open, and goes on once it is closed. The examine window closes at the switch.
- The examine window was closed while an answer was on its way: the answer is not shown.

## Windows and pieces

- Window pages and layout data: [Vendor](../../standards/windows/vendor.md) ([layouts](../../layouts/windows/vendor/)), [Trade](../../standards/windows/trade.md) ([layouts](../../layouts/windows/trade/)), [Salvage](../../standards/windows/salvage.md) ([layouts](../../layouts/windows/salvage/)), [Loot](../../standards/windows/loot.md) ([layouts](../../layouts/windows/loot/)), [Examine](../../standards/windows/examine.md) ([layouts](../../layouts/windows/examine/)), [Question](../../standards/windows/question.md) ([layouts](../../layouts/windows/question/)). Default layouts: [layouts/defaults/](../../layouts/defaults/).
- Pieces special to these windows: the amount box's `targetbar_frame`, `targetbar_close`, `slider_track`, `slider_handle_ready`, `input_low`; the `Move to Pack` list's `menu_arrow`; the target window's glass, `toolbar_examine` and `toolbar_examine_pressed`. The window pages list the rest. The trade arrows and the line between the trade's sides (#6E552E) are drawn, not pieces.
