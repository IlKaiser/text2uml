## Classes
- Object: ID
- Game
- Player
- Deck
- Card: comparison method card height→lower/equal/higher; suit=diamonds/hearts/spades/clubs
- scoring table
- Round: winning players, point value
- jack round
- solo round: type of solo=trump/jack/queen
- mandatory solo round

## Relationships
- Game: 4 Player, 1 Deck, 1 scoring table
- Deck up to 48 Card
- scoring table: any number Round
- Round both jack round and solo round
- mandatory solo round special case of solo round
- solo round exactly 1 solo player
- all inherit Object
