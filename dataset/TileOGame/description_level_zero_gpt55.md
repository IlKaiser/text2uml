## Classes

- TileOApplication — design phase before play phase; active game limit 1; no pause; no save.
- Designer — game definition, board-layout definition, tile placement, connection-piece placement, hidden-tile designation, player-start designation, action-tile-location designation, deck definition.
- Game — board game; objective: find hidden tile; player count 2..4; turn order Player 1 → Player 2 → optional Player 3 → optional Player 4; status active or ended.
- Board — game layout; tiles; on-board connection pieces.
- Tile — sides {right, left, top, bottom}; color white or black; black = visited; possible roles: hidden, action, regular.
- HiddenTile — designated tile; game-ending target; winning target.
- ActionTile — designated tile; status unknown to players before a landing event; action-card activation; temporary regular-tile duration, designer-set.
- RegularTile — tile role without action-card activation.
- ConnectionPiece — connector between adjacent tiles; location: board or spare pile.
- SpareConnectionPiecePile — reserve of 32 spare connection pieces.
- Deck — 32 action cards; ordered first-card draw.
- ActionCard — instruction from predefined choices.
- PredefinedActionChoice — choices: roll die for extra turn; connect two adjacent tiles with one spare connection piece; remove one board connection piece to spare pile; move playing piece to arbitrary non-current tile; lose next turn.
- Player — number label 1..4; turn participant; possible winner.
- PlayingPiece — per-player piece; unique color across pieces; current tile.
- Die — roll for movement; roll for extra turn.
- Turn — current player, die roll, movement along connected tiles; extra-turn effect; next-turn-loss effect.

## Relationships

- TileOApplication — Game: 1 -> 0..1 active, only one game playable at a time, pause/save unavailable.
- TileOApplication — Designer: 1 -> 1, it supports design before play.
- Designer — Game: 1 -> 1, it defines the whole game.
- Designer — Board: 1 -> 1, it defines layout, places tiles, places connection pieces.
- Designer — HiddenTile: 1 -> 1, it indicates the target tile.
- Designer — Player: 1 -> 2..4, it indicates each player's starting position.
- Designer — ActionTile: 1 -> 0..*, it indicates locations and regular-tile duration in turns.
- Designer — Deck: 1 -> 1, it defines 32 cards via predefined choices.
- Game — Board: 1 -> 1, it contains the board layout.
- Board — Tile: 1 -> 1..*, it contains placed tiles.
- Tile — Tile: 1 -> 0..1 per side, right/left/top/bottom only, at most one adjacent tile on each side.
- Tile — ConnectionPiece: 1 -> 0..1 per side, a piece connects adjacent tiles on that side.
- ConnectionPiece — Tile: 1 -> 2, it joins two adjacent tiles on the board.
- Board — ConnectionPiece: 1 -> 0..*, it holds on-board pieces.
- SpareConnectionPiecePile — ConnectionPiece: 1 -> 32, it holds spare pieces.
- Game — Player: 1 -> 2..4, turn order Player 1 then Player 2 then optional Player 3 then optional Player 4.
- Player — PlayingPiece: 1 -> 1, it has its own piece, piece color different from every other piece color.
- PlayingPiece — Tile: 1 -> 1 current, start at designer-indicated starting tile, movement along connected tiles by die roll.
- Player — Turn: 1 -> 0..*, current player rolls die and moves its playing piece.
- Turn — Die: 1 -> 1, roll value controls movement, extra-turn card uses another roll.
- Player — Tile: 1 -> 0..*, landing event on any tile changes its color white→black, visited marker.
- Game — HiddenTile: 1 -> 1, objective target, player landing event on it ends game and makes that player winner.
- Player — ActionTile: 1 -> 0..*, landing event on it reveals its status, triggers first-card draw, requires instruction execution.
- ActionTile — RegularTile: 1 -> 1 temporary role, activation converts it for designer-set number of turns.
- Deck — ActionCard: 1 -> 32, first card position available for action-tile activation.
- ActionCard — PredefinedActionChoice: 1 -> 1, chosen instruction from the five predefined choices.
