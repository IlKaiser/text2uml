## Tile-O Application

The Tile-O application lets a game designer design a board game and then lets players play it. Only one game can be played at a time, and it cannot be paused or saved. The objective is to find a hidden tile on the board. Two to four players take turns moving their playing pieces along connected tiles based on a die roll. Each playing piece has a different color.

### Designing the Game

The designer defines the entire game, including the board layout. The designer places tiles on the board and links them with connection pieces. A tile can connect to other tiles on its right, left, top, and bottom sides, with at most one tile connected per side. The designer also indicates the hidden tile, each player's starting position, and the locations of action tiles.

The designer additionally defines a deck of 32 action cards, choosing from these predefined options:
1. Roll the die for an extra turn.
2. Connect two adjacent tiles using a connection piece from the pile of 32 spare connection pieces.
3. Remove a connection piece from the board and return it to the pile of spare connection pieces.
4. Move your playing piece to any tile other than your current one.
5. Lose your next turn.

### Playing the Game

Players take turns in order: Player 1, Player 2, Player 3 (if present), and Player 4 (if present). On their turn, a player rolls the die and moves their playing piece along connected tiles. The rules for the tile a player lands on are:

- **Any tile:** Its color changes from white to black to show it has been visited.
- **Hidden tile:** The game ends and the player wins.
- **Action tile:** The player takes the top action card from the deck and follows its instructions. The action tile then becomes a regular tile for a number of turns specified by the designer.

Players do not know whether a tile is an action tile until they land on it.
