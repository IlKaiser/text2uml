**Classes**
User — unique username, password, player/admin role, login mode selection
Game — unique name, published status, saved/paused state, hall of fame
Block — color, point value (1–1000), grid position, visibility state
Level — sequence number (1–99), block arrangement, random selection flag, initial block count, speed/length parameters
HallOfFame — stored total scores, high score competition arena
Ball — movement speed, direction, bounce behavior, center start position, straight drop trajectory
Paddle — adjustable length (max/min), horizontal position, bottom middle placement
Life — remaining count (initial 3, decrement on bottom wall contact)
Score — accumulated points, displayed upon game end
GridPosition — row/column coordinates (e.g., 1/1, 2/1)
PlayArea — game boundaries, contains blocks/ball/paddle/walls
Wall — top/left/right/bottom edges, bounce/out-of-bounds triggers
SaveState — level completion/pause trigger, player resume capability, manual level advancement

**Relationships**
User and Player (1 -> 1), mandatory role assignment, shared password, login mode selection.
User and Admin (1 -> 0..1), optional role assignment, exclusive per game constraint with it.
Admin and Game (1 -> 0..*), creation authority, single admin per game limit, defining blocks and levels for it.
Game and Block (1 -> 0..*), design phase definition, color/point assignment (1–1000) for it.
Game and Level (1 -> 1..99), sequential numbering, admin-defined parameters for it.
Level and Block (1 -> 0..*), grid placement arrangement, random selection option for it.
Game and HallOfFame (1 -> 1), score storage, high score competition arena for it.
Player and Game (0..* -> 0..*), published access requirement, single concurrent session limit for it.
Player and Paddle (1 -> 1), horizontal movement control, bottom area positioning for it.
Paddle and Ball (1 -> 1), bounce interaction, directional redirection for it.
Ball and Block (1 -> 0..*), collision detection, disappearance trigger, point scoring, last block hit triggers level advancement for it.
Ball and Wall (1 -> 4), top/side bounce behavior, bottom out-of-bounds trigger for it.
Player and Life (1 -> 1..3), initial count allocation, decrement on bottom wall contact, zero count triggers game end for it.
Player and Score (1 -> 1), point accumulation, hall of fame display upon completion, last level finish triggers game end for it.
Game and SaveState (1 -> 0..1), level completion/pause trigger, player resume capability, manual level advancement for it.
Level and Ball (1 -> 1), speed increase factor, minimum speed specification for it.
Level and Paddle (1 -> 1), length reduction factor, maximum/minimum length specification for it.
Block and GridPosition (1 -> 1), row/column coordinate assignment for it.
PlayArea and Game (1 -> 1), boundary container, block/ball/paddle/wall placement for it.
