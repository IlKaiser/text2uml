## Classes
- Tile-O: one game at a time, no pause/save; objective find hidden tile
- Game: designed by designer, played by players
- Designer: defines game, board layout, deck
- Player: 2–4; Player1 starts, then Player2, Player3, Player4; takes turns, wins
- PlayingPiece: color (different per piece), moves along connected tiles
- Board: layout
- Tile: color white→black when visited; sides right/left/top/bottom (max 1 connection each); types hidden, action, regular; action reverts to regular for N turns
- ConnectionPiece: pile of 32 spare
- Die: roll
- Deck: 32 action cards
- ActionCard: instructions; (i) roll die extra turn, (ii) connect two adjacent tiles w/ connection piece from pile, (iii) remove connection piece to spare pile, (iv) move piece to arbitrary non-current tile, (v) lose next turn

## Relationships
- Designer designs Game, defines Board layout, Deck
- Designer places Tiles, connects w/ ConnectionPieces, indicates hidden tile, starting positions, action tile locations
- Game played by 2–4 Players
- Player owns PlayingPiece
- Board has Tiles connected by ConnectionPieces
- Tile connects Tile (right/left/top/bottom, max1/side)
- Deck contains 32 ActionCards
- Player lands hidden tile → wins, game ends
- Player lands action tile → takes first ActionCard, follows instructions; in addition tile→regular N turns
