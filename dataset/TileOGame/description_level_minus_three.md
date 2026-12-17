## Classes
- Tile-O application: one game at a time, no pause/save; objective find hidden tile
- game designer/designer
- board game: layout
- player: 2–4; take turns; Player 1 starts, Player 2, Player 3, Player 4
- playing piece: color (different)
- die: roll
- board
- tile: color white→black (visited); right side, left side, top side, bottom side (max 1 each)
- regular tile
- hidden tile: land→game ends, player wins
- action tile: land→take first action card; turns regular tile for number of turns (set by designer); unknown until landed
- connection piece; pile of 32 spare connection pieces
- deck: 32 action cards
- action card/instructions: (i) roll die extra turn, (ii) connect two adjacent tiles w/ connection piece, (iii) remove connection piece to spare pile, (iv) move playing piece to arbitrary non-current tile, (v) lose next turn

## Relationships
- designer defines game, board layout, places tiles, connects with connection pieces
- designer indicates hidden tile, starting positions per player, action tile locations, number of turns
- designer defines deck of 32 action cards
- player has playing piece
- player rolls die, moves playing piece along connected tiles
- tile connected to tiles each side (max 1)
- player lands action tile→takes action card from deck, follows instructions
