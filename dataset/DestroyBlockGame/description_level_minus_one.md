## Classes
- User: username(unique), password; always Player, optionally Admin; admin mode/play mode login
- Player: three lives, total score, high score
- Admin: creates/designs/publishes game
- Game: name(unique); minballspeedx, minballspeedy, speedIncreaseFactor, ballspeedincreasefactor, maxpaddlelength, minpaddlelength, currentlevel, nrblocksperlevel; published, saved, paused/resumed; next level on player confirmation; one played at a time
- HallOfFame: halloffameentry, mostrecententry, high score
- Block: color(red/green/blue), points(1–1000), gridhorizontalposition, gridverticalposition(1/1)
- Level: number(1–99), starting arrangement, israndom, blocksCount(same per level)
- Ball: speed, balldirectionx, balldirectiony, currentballx, currentbally; center start, drops straight, bounces top/side walls, out-of-bounds bottom
- Paddle: currentpaddlelength(max→min), currentpaddlex, currentpaddley; middle bottom, moves right/left
- PlayArea: top, bottom, side walls, center
- PlayedGame, PlayedBall, PlayedPaddle, PlayedBlockAssignment: saved state

## Relationships
- Admin designs/creates/publishes Game (one Admin per Game)
- Game has HallOfFame, Blocks(set), Levels(several)
- Level blockassignment: Blocks in grid; israndom
- Player plays PlayedGame (many games, same multiple times, not parallel)
- Player scores hit Block points; advances on last block; loses life out-of-bounds
- Players compete high score in HallOfFame
- User=Player one game, Admin another; not both same game
