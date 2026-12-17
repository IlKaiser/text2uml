## Classes
- Team Sports Scouting System
- Club
- person: firstname, lastname
- Employee: headcoach, director, scout, headscout
- playerprofile (designated): future signings
- target position: GK, LB
- playerattribute: name, value
- Player
- long list
- short list
- scoutingassignment: status
- scoutreport: pros, cons, recommendation {key player, first team player, reserve team player, prospective player, not a good signing}
- scoutkind
- Offer (official)

## Relationships
- Club employs headcoach, director, scouts
- Employee is person
- headcoach identifies playerprofile
- playerprofile includes target positions, playerattribute
- scout notes players on long list matching target profile
- headscout evaluates long list, sets up scoutingassignment
- scout submits scoutreport on assignment completion
- headcoach + headscout compare results, move players to short list
- short-listed player → scouting rounds via scoutingassignment (some by headscout)
- headscout recommends player for signing
- director makes Offer for player
