## Classes
- Object: ID (unique)
- Game
- Player
- Deck
- Card: comparison method (lower/equal/higher), suit (diamonds/hearts/spades/clubs)
- ScoringTable
- Round: winning players, point value
- JackRound
- SoloRound: type of solo (trump/jack/queen)
- MandatorySoloRound

## Relationships
- Game has 4 Player, 1 Deck, 1 ScoringTable
- Deck has ≤48 Card
- ScoringTable has any number Round
- Round has winning Player
- JackRound is-a Round
- SoloRound is-a Round
- MandatorySoloRound is-a SoloRound
- SoloRound has exactly 1 solo Player
- Object superclass of Game, Player, Deck, Card, ScoringTable, Round
