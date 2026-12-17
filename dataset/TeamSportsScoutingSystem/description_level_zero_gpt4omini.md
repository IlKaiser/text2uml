## Classes
- Team Sports Scouting System — used by employees (head coach, director, scouts).
- Head Coach — identifies player profiles (target positions, attributes).
- Director — makes official offers for players.
- Scout — notes players on a long list, submits scouting reports (pros, cons, recommendations).
- Head Scout — evaluates long list, sets up scouting assignments, recommends players for signing.

## Relationships
- Head Coach, 1 -> 0..* designated player profiles (for future signings).
- Scout, 0..* -> 1 long list (of players matching target profiles).
- Head Scout, 1 -> 0..* scouting assignments (to investigate specific players).
- Scout, 1 -> 1 scouting report (submitted upon assignment completion).
- Head Coach, 1 -> 0..* short list (decided upon after comparing scouting results).
- Head Scout, 1 -> 0..* additional rounds of scouting (for short-listed players).
- Head Scout, 1 -> 1 player recommendation (for signing).
- Director, 1 -> 1 official offer (made for recommended player).
