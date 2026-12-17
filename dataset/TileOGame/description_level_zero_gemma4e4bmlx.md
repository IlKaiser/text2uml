Classes
Game Designer — defines game layout, indicates hidden tile/starting positions/action tile locations.
Game — has board layout, objective is to find a hidden tile, cannot be paused or saved.
Player — takes turns, moves playing pieces (2-4), has a different color.
Playing Piece — has a distinct color.
Tile — can be connected on 4 sides (R, L, T, B), changes color (white to black).
Connection Piece — used for connecting tiles, exists in a pile of 32 spare pieces.
Action Card — part of a deck (32 cards), has predefined choices (5 types).
Die — is rolled during turns.

Relationships
Game Designer -> Game (1 -> 1, defining the whole game structure)
Game -> Tile (1 -> 0..*, forming the board layout)
Game -> Player (1 -> 2..4, taking sequential turns)
Player -> Playing Piece (1 -> 1, having a distinct color)
Tile <-> Tile (many <-> many, connected via Connection Pieces on R/L/T/B sides, max one connection per side)
Tile -> Action Card (0..* -> 1, being landed upon triggers card usage)
Action Card -> Die (0..* -> 1, instructions involve rolling the die for extra turns)
