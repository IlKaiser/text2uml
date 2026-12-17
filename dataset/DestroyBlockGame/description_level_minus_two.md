## Classes
- DestroyBlock application: admin mode/play mode at login
- User: username(unique), password; always Player, optionally Admin
- Player: lives(start 3), total score
- Admin: one per game
- Game: name(unique); published
- HallOfFame: entry, high score
- Block: color, points(1–1000), grid position(1/1)
- Level: number(Level 1, max 99), starting arrangement, random, number of blocks shown at beginning, minimum speed, speed increase factor, maximum length, minimum length
- Ball: speed, direction; center, drops straight
- Paddle: length(max→min), left/right, bottom middle
- PlayArea: top wall, left/right side walls, bottom wall, cell, grid system

## Relationships
- User is Player, optionally Admin; same password
- Admin creates/designs/publishes Game (1 per Game)
- Game has one HallOfFame
- Game defined by set of Blocks
- Game has several Levels
- Level: Blocks in grid cells; random selects blocks at top
- Player plays published Game; competes high score in HallOfFame
- beginning of game/level: blocks at top, ball center, paddle bottom middle
- Ball bounces off walls/blocks; hit Block disappears, Player scores points
- Ball hits last Block → next level (player confirmation)
- Ball reaches bottom → out-of-bounds, lose one life
- all lives lost or last level finished → game ends, total score in HallOfFame
- Game saved at end of level/pause; paused resumed by Player
- User player for one game, admin for another; not both same game
- Player plays different games, same game multiple times; no parallel play
