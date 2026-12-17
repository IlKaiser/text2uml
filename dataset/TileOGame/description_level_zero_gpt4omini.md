## Classes
- GameDesigner — defines the game, places tiles, connects tiles, indicates hidden tile, starting positions, action tiles, and action card deck.
- Game — allows players to play, has one hidden tile, and cannot be paused or saved.
- Player — takes turns, moves playing piece, and has a different color.
- Tile — can be connected to other tiles on its right, left, top, and bottom sides.
- ActionCard — has predefined actions for players to take.
- ConnectionPiece — connects tiles.

## Relationships
- GameDesigner creates Game (1 -> 1).
- Game has Players (1 -> 2..4).
- Game has Tiles (1 -> 0..*).
- Tile connects to Tiles (0..* -> 0..*).
- Game has ActionCards (1 -> 32).
- Player uses ActionCard (1 -> 0..*).
- Player moves to Tile (1 -> 0..*).
- Tile changes color when visited (1 -> 0..*).
- ActionTile turns into regular Tile for a number of turns (1 -> 0..*).
