## Classes
- Object: ID
- Game
- Player
- Deck
- Card: comparison(height→lower/equal/higher); suit=diamonds/hearts/spades/clubs
- ScoringTable
- Round: winningPlayers, pointValue
- JackRound
- SoloRound: typeOfSolo=trump/jack/queen; soloPlayer
- MandatorySoloRound
- system

## Relationships
- Game: 4 Players, 1 Deck, 1 ScoringTable
- Deck ≤48 Cards
- ScoringTable: any number Rounds
- Round is JackRound and/or SoloRound (addition)
- MandatorySoloRound special case SoloRound
- SoloRound exactly 1 soloPlayer
- all inherit Object(ID)
