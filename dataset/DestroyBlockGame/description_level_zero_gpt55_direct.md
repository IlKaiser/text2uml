## Classes

- DestroyBlockApplication — admin design before player play; login mode selection; play-area setup; level/game save; game-end total-score display.
- User — unique username; password shared across Player/Admin roles; always Player; optional Admin; login choice: admin mode or play mode.
- Player — User role; admin-published Game play; Paddle movement right/left; three starting lives; score from hit Blocks; pause/resume; next-Level confirmation; high-score competition; one active Game only.
- Admin — optional User role; Game creation/design/publication; Block, Level, initial block count, Ball speed parameters, Paddle length parameters.
- Game — unique name; own HallOfFame; publication status; admin-defined Block set; several Levels; same initial Block count per Level; minimum Ball speed; speed increase factor; maximum/minimum Paddle length.
- HallOfFame — Game-owned high-score board; total-score display; entries.
- HallOfFameEntry — Player entry in a Game HallOfFame; total score at Game end.
- Block — color; points 1..1000; Level arrangement element; top-of-play-area placement; disappearance after hit.
- Level — number 1..99, first number 1; initial Block arrangement; random flag; top Blocks from Game Block set; last-Block completion; Player-confirmed next start.
- GridSystem — Cell layout; grid positions x/y; top-left 1/1, right neighbor 2/1, lower neighbor 1/2.
- Cell — GridSystem position; one Block placement target.
- PlayArea — top Block area; Ball center start; Paddle bottom-middle start; top/right/left/bottom Walls.
- Ball — speed; direction; center start; straight downward drop; bounce behavior; bottom out-of-bounds state.
- Paddle — Player-controlled bottom object; right/left movement; length, maximum-to-minimum reduction by Level.
- Wall — boundary role; top/right/left bounce boundary; bottom out-of-bounds boundary.

## Relationships

- DestroyBlockApplication — Game, 1 -> 0..* (admin design first; player play after admin publication; setup at game/level start; save at level end or Player pause; paused Game resumable by Player; game end at all three lives lost or last Level finished; total score displayed in its HallOfFame).
- User — Player, 1 -> 1 (every account has it; shared password).
- User — Admin, 1 -> 0..1 (optional role; shared password; admin/play mode choice at login).
- User — Game, 0..* -> 0..* (Player role for one Game and Admin role for another allowed; both roles for same Game forbidden).
- Admin — Game, 1 -> 0..* (per Admin; per Game -> 1; sole admin; only Admin may create; Admin publishes Game for play).
- Admin — Block, 1 -> 0..* (defines set for Game; color and points 1..1000).
- Admin — Level, 1 -> 0..* (defines count, numbers, arrangements, random flags).
- Game — HallOfFame, 1 -> 1 (its own; Players compete there for high score and entries).
- HallOfFame — HallOfFameEntry, 1 -> 0..* (total-score entries at Game end).
- Player — HallOfFameEntry, 1 -> 0..* (entry competition; total scores).
- Game — Block, 1 -> 0..* (admin-defined set; random Levels draw top Blocks from it).
- Game — Level, 1 -> 1..99 (several; numbers start at 1; maximum 99).
- Game — Ball, 1 -> 1 (minimum speed and speed increase factor admin-specified; speed starts at minimum).
- Game — Paddle, 1 -> 1 (maximum and minimum length admin-specified; length starts at maximum).
- Level — Ball, 1 -> 1 (speed increase per Level via Game factor).
- Level — Paddle, 1 -> 1 (gradual length reduction per Level from Game maximum to minimum).
- Level — Block, 1 -> 0..* (initial arrangement; same count at beginning of every Level in Game; random Level: top Blocks chosen from Game Block set).
- Block — Cell, 1 -> 1 (placement in one GridSystem Cell).
- GridSystem — Cell, 1 -> 0..* (positions x/y; top-left 1/1; right 2/1; below 1/2).
- Game — PlayArea, 1 -> 0..1 (play phase).
- PlayArea — Block, 1 -> 0..* (Blocks at top at beginning of game or Level; arrangement per design phase).
- PlayArea — Ball, 1 -> 1 (center placement at beginning of game or Level; straight drop toward bottom).
- PlayArea — Paddle, 1 -> 1 (bottom-middle placement at beginning of game or Level).
- PlayArea — Wall, 1 -> 4 (top, right side, left side, bottom).
- Player — Game, 0..* -> 0..* (published Games only; different Games and same Game multiple times; starts each play with three lives; one active Game at any point, no parallel play).
- Player — Paddle, 1 -> 0..1 (movement right/left at bottom; Ball bounce toward Blocks).
- Ball — Paddle, 1 -> 0..1 (contact: bounce toward Blocks).
- Ball — Wall, 1 -> 4 (top/right/left contact: bounce; bottom contact: out-of-bounds plus Player loses one life).
- Ball — Block, 1 -> 0..* (hit: Ball bounces back, Block disappears, Player scores its points; last Block hit: Player advances to next Level).
- Player — Level, 1 -> 0..* (advance after last Block hit; next Level start only upon Player confirmation, no automatic start).
