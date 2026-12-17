## Classes

- **Team Sports Scouting System** — system used by various club employees.
- **Employee** — general club employee role.
- **Head Coach** — employee (identifies designated player profiles, decides short list moves with head scout).
- **Director** — employee (makes official offers for players).
- **Scout** — employee (notes players on long list, submits scouting reports).
- **Head Scout** — scout (evaluates long list, sets up scouting assignments, carries out some assignments himself, recommends players for signing, decides short list moves with head coach).
- **Player Profile** — designated profile for future signings (includes target positions and player attributes).
- **Target Position** — designated position for a player (e.g. GK, LB).
- **Player Attribute** — identified by a name and a value.
- **Player** — scouted individual.
- **Long List** — list of players noted by scouts matching a designated target profile.
- **Scouting Assignment** — assignment to investigate a specific player more thoroughly.
- **Scouting Report** — submitted by scout upon assignment completion (includes pros, cons, recommendation).
- **Recommendation** — scouting report outcome (e.g. key player, first team player, reserve team player, prospective player, not a good signing).
- **Short List** — list of players moved from long list after comparing first scouting results.
- **Official Offer** — made by director for a player finally recommended for signing.

## Relationships

- Team Sports Scouting System is used by various Employees (1 -> 0..*).
- Head Coach, Director, and Scout are each Employees (1 -> 1 each).
- Head Scout is a Scout (1 -> 1).
- Head Coach identifies Player Profiles (1 -> 0..*).
- Player Profile includes Target Positions (1 -> 0..*) and Player Attributes (1 -> 0..*).
- Scout notes Players on Long List (0..* -> 0..*), matching a designated target profile.
- Head Scout evaluates Long List (1 -> 1) and sets up Scouting Assignments (1 -> 0..*).
- Scouting Assignment investigates a specific Player (1 -> 1).
- Scout submits Scouting Report upon completion of a Scouting Assignment (1 -> 1).
- Scouting Report includes a Recommendation (1 -> 1).
- Head Coach and Head Scout decide which Players move to Short List (2 -> 0..*), after comparing first scouting results for a designated player profile.
- Short-listed Players can have several rounds of Scouting Assignments (1 -> 0..*), some carried out by the Head Scout himself.
- Head Scout recommends a Player for signing (1 -> 0..*), prompting the Director to make an Official Offer for that Player (1 -> 1).
