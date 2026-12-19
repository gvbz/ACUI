# House, barber and chess

AC++ gives the player's house a page of its own in the `World` section, draws the covenant crystal's panel, the barber and the chess board as AC++ windows, and asks their questions in its question window. The game's own rules decide every payment, change of look and chess move; AC++ shows the state and calls the client's steps. Player's view: [House, barber and chess](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#house-barber-and-chess).

## Rules

### The House page

- The `House` page of the `World` section. It asks the server for the house's data each time the page opens. The client also asks once on entering the world, for the Map page's house mark; the server sends the data again by itself after a purchase or a payment.
- Until the server answers, both boxes are empty. The page is worked out again when the data changes and every minute.
- No house owned: `House` reads `You do not own a house.`; `Next Purchase` shows `Landscape House` and `Apartment`.
- A house owned:

| Group | Rows |
|---|---|
| `House` | `Type`: `Cottage`, `Villa`, `Mansion` or `Apartment`. `Location`: a coordinate link (not for an apartment, and only when its outdoor place is known). `Bought`: the purchase date |
| `Purchase Price` | One row per item: its name, singular when one is required, else its plural (or the name with an s), and the amount |
| `Maintenance` | One row per item: paid / required, the paid amount yellow while short. `Status`, then the dates below |
| `Next Purchase` | `Landscape House`, `Apartment` |

- Maintenance: the period is 30 days, 90 for an apartment, counted from the house's rent time.
  - `Status` is `Maintenance Free` (and no date rows), `Paid for This Period` when every item is paid, else `Not Paid` in yellow.
  - `Period Ends`: rent time plus one period.
  - Paid: `Next Due`, rent time plus two periods. Not paid: `Pay By`, rent time plus one period, in yellow.
- `Next Purchase`: another landscape house can be bought 30 days after the character's last house purchase time. While that is ahead, `Landscape House` shows that date. Otherwise it shows `Now` with no house, or `After Abandoning` with one. `Apartment` shows `Now` with no house, `After Abandoning` with one.
- Dates are local time, written as the Character page's birth date. Values are green (#79D279), short amounts and unpaid dates yellow (#E6C85A).
- `Location`: the house's outdoor cell. The world position (landblock X × 192 + local X, the same for Y) is cut into 24 m cells; the cell is used only inside the 48,960 m world. Its text is |(cell Y − 1,024) × 0.1 + 0.5| with S below cell 1,024 else N, then the same for X with W or E, one decimal each (48.0N, 29.1E). A click sets the destination, named House, and centers the Map page's view on it; the Map page is not opened ([Map and Atlas pages](map_and_atlas.md)).
- The Map page marks an owned landscape house at that cell.
- `House Recall` is available while a house is owned. It sends the house recall request; the server does the rest and answers in chat.

### The House window (the covenant crystal)

- Opens when the player uses a house's crystal and the client opens its house offer; closes with it: Close, Escape, walking more than 9 m from the crystal, a vendor, loot, trade or salvage window opening, or the server's own close. Mouse look ends when it opens, as for the [vendor and trade windows](vendor_trade_loot.md).
- Tabs `Buy` and `Maintenance`. A tab change is not taken while a stack split waits or the house question is open.
- The text, right-aligned: `Owner:` and the owner's name in green, or `None` in grey. A name too long for the room is cut with an ellipsis, and the whole line shows in a tooltip over it. Then one line per requirement of the tab: given / required and the name (singular for one, else plural). Given is what is already paid plus what lies in the row, at most the requirement; green (#79D279) when it reaches it, yellow (#E6C85A) when short. Numbers have thousands separators.
- The window grows 22 design pixels for each text line past three.
- Items come in by a drag from the Backpack page, a pack window or the main pack's window: one item, several selected items, part of a stack (the split box first), or a whole side pack, its protected items left out. Only what the house still needs is taken; the client's own rule leaves the rest without a word. Items never leave their packs until payment.
- A click selects an item in the row (it also becomes the game's selection). A double click, or a drag out of the row let go outside the window, takes it out. A right click opens `Examine`.

| Button | Available when | Does |
|---|---|---|
| `Clear Item` | An item of the row is selected | Takes it out of the row |
| `Clear List` | The row has items | Takes them all out |
| `Buy House` (`Buy` tab) or `Pay Maintenance` (`Maintenance` tab) | The client's own check says the row pays, and no split waits | The client's payment step |

- Buying a landscape house asks first, with the title `Buy House`, the text When you buy a landscape house like this one, you are restricted from buying another for 30 days. Are you sure you want to buy this house?, and the buttons `Buy House` and `Cancel`. Paying the maintenance of someone else's house asks with the title `Pay Maintenance`, the text You are paying maintenance on someone else's house. Are you sure you wish to continue?, and `Pay Maintenance` and `Cancel`. Other payments ask nothing.

### Barber

- Opens when the server starts the barber, and closes if the server's barber goes away. Mouse look ends when it opens.
- Rows, each with a left and a right arrow: `Hair Style`, `Eyes`, `Nose`, `Mouth` (nose and mouth only when the heritage and sex have choices for them), and `Skin`, whose arrows are always drawn not available. An arrow steps through that row's choices and wraps around at both ends.
- An arrow, or a click on a row's label, makes the colors show that row: hair colors for the hair, eye colors for the eyes, the skin's one color for nose, mouth and skin; at most nine spots. A click on a spot chooses the hair or eye color.
- The shade, 0 to 1: the hair's shade for the hair, the skin's shade for nose, mouth and skin. The eyes have none.
- Heritages with an option of their own get a check box with the game's own text for that option.
- The head's preview: each rotate arrow turns it, at 120 degrees a second, until pressed again; the two turn opposite ways. A drag on the preview turns it by the pointer's travel. The wheel zooms out and in, a tenth a notch, from 0 to 1; zoomed out past 0 the head plays its idle animation.
- `Apply` sends the barber's finish message with the new look and closes the window.
- `Cancel`, Close and Escape send the same finish message with the look unchanged, so the server ends its barber, and close the window. The game's own barber sends nothing on cancel; AC++ always does.
- Turning AC++ on or off while the barber is open cancels it the same way.

### Chess

- The window takes the place of the game's chess panel page and opens whenever the game opens it: joining a game at a chessboard, or a click on the status bar's `Chess` sign, which is lit while a game goes on. Title `Chess`. Mouse look ends while it is open.
- Not in a game: no pieces, and the text `Double-click a chessboard in the world to join a game. Board pieces will appear here once joined.` The window is shorter then, and grows when a game starts.
- The board is turned so the player's own color is at the bottom; for black the files also run the other way. The file letters and rank numbers follow the turn.
- Pieces are the game's own pictures: white pawn, bishop, knight, rook, queen and king are 0x06004CFD to 0x06004D02 in that order, black's are the next six.
- Clicks count only while the game has started, it is the player's turn, no move is waiting for the server, and no resignation is under way:
  1. A click on one of the player's pieces selects it (the game's selection frame on its square).
  2. A click on the selected square again clears the selection.
  3. A click on another of the player's pieces selects that one.
  4. A click on any other square sends the move and clears the selection. The server decides whether it is legal; its messages show in chat.
- `Resign` asks Are you sure you want to resign this game? with `Yes` and `No`. `Stalemate` offers a draw; while the offer stands the button reads `Retract` and takes it back.
- Close or Escape closes the window; the game goes on. Turning AC++ on or off closes it too.

## What it needs from the client

- The house data the server sends on request (owned or not, type, purchase and rent times, maintenance free or not, purchase and maintenance items with paid amounts, position), the character's last house purchase time, and the house query and house recall requests.
- The crystal's house offer: the owner's name, the items given for each tab, the can-pay check, the staging rule for given items, the house questions, and the payment step.
- The barber data the server sends (the current look, heritage and sex), the character creation data from the game files (hair styles, eyes, noses, mouths, colors and palettes, the heritage option's text), a 3D preview of the head, and the barber's finish message.
- The chess state: the board, the player's color, whose turn it is, a waiting move, an open draw offer, and the move, resign and draw messages, with the game's chess panel open and close.
- The shared destination of the [Map and Atlas pages](map_and_atlas.md).

## Options and saved state

- No options. Nothing is saved beyond the windows' places, kept per computer as every window's.

## Edge cases

- The House page opens before the server answers: the boxes stay empty until it does.
- An apartment has no `Location` row and no map mark; a house whose position is off the map has neither either.
- The owner of the crystal's house has no name: `Owner:` `None`.
- A split is waiting at the crystal: the payment button and the tabs wait for it.
- The barber's data cannot be read from the game files: the window does not open.
- The chess window is closed during a game: the game goes on, and the status bar's `Chess` sign opens the window again.

## Windows and pieces

- Window pages and layout data: [World](../../standards/windows/world.md#house) ([layouts](../../layouts/windows/world/)), [House](../../standards/windows/house.md) ([layouts](../../layouts/windows/house/)), [Barber](../../standards/windows/barber.md) ([layouts](../../layouts/windows/barber/)), [Chess](../../standards/windows/chess.md) ([layouts](../../layouts/windows/chess/)), [Question](../../standards/windows/question.md) ([layouts](../../layouts/windows/question/)). Default layouts: [layouts/defaults/](../../layouts/defaults/).
- Pieces special to these: `status_sym_chess_on` and `status_sym_chess_off` for the status bar's sign ([Status bar](status_bar.md)); `check_off` and `check_on` for the barber's heritage option. The window pages list the rest. The barber's color dial, arrows and preview, the chess board and the House page's link are drawn.
