## Classes

- **User** — username (unique), password, login mode (admin or play)
- **Player** — password (same as user), lives (starts at 3), score
- **Admin** — password (same as user)
- **Game** — name (unique), published, minSpeed, speedIncreaseFactor, maxPaddleLength, minPaddleLength, numBlocksPerLevel
- **Level** — number (1 to 99), random (boolean), startingArrangement
- **Block** — color, points (1–1000), gridPosition
- **GridSystem** — cells with positions (x/y, starting at 1/1)
- **Ball** — speed, direction
- **Paddle** — length, position
- **HallOfFame** — totalScore, highScore

## Relationships

- User is always a Player (1 -> 1), optionally an Admin (1 -> 0..1), sharing the same password across both roles.
- Admin creates Game (1 -> 0..*), only it may do so.
- Game has HallOfFame (1 -> 1), its own.
- It has Levels (1 -> 1..99), numbered starting at Level 1, maximum 99.
- It has a set of Blocks (1 -> 0..*), defined by the admin.
- Level has starting arrangement of them (1 -> 0..*), each placed in one cell of the grid system.
- Block placed in one cell of GridSystem (1 -> 1), its positions starting at 1/1 top-left.
- Admin per Game (1 -> 1), only one per it.
- User cannot be both Player and Admin for the same one.
- Player plays Game (0..* -> 0..*), may play different ones and the same one multiple times, only one playable at any point in time (no parallel play).
- It competes for high score in HallOfFame (0..* -> 1), they compete against each other.
- Game has Ball (1 -> 1), placed in center of play area, drops straight down.
- Player has Paddle (1 -> 1), positioned middle at bottom, moves right or left.
- It bounces from top wall and two side walls (1 -> 3).
- Ball hits Block (0..* -> 0..*), it bounces back, it disappears, player scores its points.
- It hits last one, player advances to next Level (1 -> 0..1).
- It reaches bottom wall, player loses one life (1 -> 1).
- Player loses all three lives or finishes last Level, it ends, total score displayed in its HallOfFame.
- Game saved at end of Level or on pause, paused one resumable by player.
- Next one starts only upon its confirmation, not automatically.
