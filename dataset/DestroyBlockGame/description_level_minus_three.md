## Classes
- User: username(unique), password; always Player, optionally Admin; adminmode/playmode login
- Admin: creates/designs/publishes game; one per game
- Player: three lives; competes highscore
- Game: name(unique); minimumspeed, speedIncreaseFactor, maximumlength, minimumlength, numberofblocks; published, saved/paused/resumed; totalScore
- HallOfFame: per game; highscore entry
- Block: color, points(1–1000), gridposition(1/1,2/1,1/2)
- Level: levelnumber(Level1, maximumnumberoflevels=99), startingArrangement, random, numberofblocks(same)
- Ball: speed, direction; center start, drops straight; bounces top/right/left walls; out-of-bounds bottom wall
- Paddle: maximumlength→minimumlength; moves right/left bottom
- PlayArea

## Relationships
- User always Player, optionally Admin; not both same game; player one/admin another
- Admin creates/designs Game
- Game has own HallOfFame
- Admin defines set of Blocks
- Game has several Levels
- Level places Blocks in grid cells
- Player plays published Game; different games, same game multiple times; one at a time (no parallel)
- Ball hits Block→bounces, block disappears, player scores points
- Ball hits last block→advance next level (player confirmation)
- Ball reaches bottom→out-of-bounds, lose one life
- all three lives lost / last level finished→game ends, totalScore in HallOfFame
- Players compete highscore in HallOfFame
