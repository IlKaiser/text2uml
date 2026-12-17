## Classes
- TeamSportsScoutingSystem
- Club
- Employee
- HeadCoach
- Director
- Scout
- HeadScout
- Player
- PlayerProfile: designated, future signings
- TargetPosition: GK, LB
- PlayerAttribute: name, value
- LongList
- ShortList
- ScoutingAssignment
- ScoutingReport: pros, cons, recommendation (key player, first team player, reserve team player, prospective player, not a good signing)
- Offer: official

## Relationships
- Club employs Employee: HeadCoach, Director, Scout, HeadScout
- HeadCoach identifies PlayerProfile
- PlayerProfile has TargetPosition, PlayerAttribute
- Scout notes Player on LongList matching target profile
- HeadScout evaluates LongList, sets up ScoutingAssignment
- ScoutingAssignment investigates Player, by Scout/HeadScout
- Scout submits ScoutingReport per ScoutingAssignment about Player
- HeadCoach+HeadScout compare first results, move Player to ShortList
- short-listed Player → several ScoutingAssignment rounds
- HeadScout recommends Player signing → Director makes Offer
