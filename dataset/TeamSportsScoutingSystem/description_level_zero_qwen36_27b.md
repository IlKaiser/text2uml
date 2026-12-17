## Classes
- Team Sports Scouting System — utilized by club employees
- Head Coach — identifies designated player profiles for future signings
- Director — makes official offers for players
- Scout — notes players on long list, investigates players, submits scouting reports
- Head Scout — evaluates long list, sets up scouting assignments, carries out assignments, recommends players for signing
- Player Profile — designated target positions, other player attributes (name, value)
- Player — noted on long list, investigated, moved to short list, recommended for signing
- Long List — contains players matching target profiles, periodically evaluated
- Scouting Assignment — set up to investigate specific players, carried out by scouts
- Scouting Report — submitted upon assignment completion, includes pros, cons, recommendation
- Short List — contains players moved after comparing first scouting results
- Official Offer — made by director for recommended players

## Relationships
- Team Sports Scouting System (1 -> 0..*) Head Coach, (utilization by club employees for scouting operations, alongside the Director, Scout, and Head Scout).
- Head Coach (1 -> 0..*) Player Profile, (identification of designated target positions and other attributes (name, value) for future signings).
- Scout (0..* -> 0..*) Player, (notation on a Long List matching its designated target profile at any time).
- Head Scout (1 -> 1) Long List, (periodic evaluation during setup of Scouting Assignments for its team).
- Head Scout (1 -> 0..*) Scouting Assignment, (setup for investigation of it more thoroughly).
- Scout (0..* -> 0..*) Scouting Assignment, (execution of each task, with it performing some of them).
- Scout (0..* -> 0..*) Scouting Report, (submission about it upon assignment completion, with pros, cons, and a recommendation (e.g., key player, first team player, reserve team player, prospective player, not a good signing)).
- Head Coach (0..* -> 0..*) Player, (joint comparison with the Head Scout of first scouting results for it to decide which individuals move to the Short List).
- Player (0..* -> 0..*) Scouting Assignment, (execution of several other rounds of scouting as part of assignments while on it).
- Head Scout (1 -> 0..*) Player, (recommendation for signing to trigger an Official Offer from it).
- Director (1 -> 0..*) Official Offer, (creation for it).
- Player (0..* -> 1) Short List, (inclusion after comparing first scouting results).
- Scouting Report (0..* -> 1) Player, (documentation of pros, cons, and recommendation).
- Official Offer (0..* -> 1) Player, (formal proposal for signing).
