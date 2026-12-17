## Classes
- Object: ID (unique)
- Game
- Player
- Deck
- Card: comparison method (lower/equal/higher card height); suit (diamonds, hearts, spades, clubs)
- ScoringTable
- Round: winning players, point value
- JackRound
- SoloRound: type of solo (trump/jack/queen solo)
- MandatorySoloRound

## Relationships
- Game—Player: 1—4
- Game—Deck: 1—1
- Game—ScoringTable: 1—1
- Deck—Card: 1—0..48
- ScoringTable—Round: 1—0..*
- Round—Player (winning): 1—many
- JackRound—Round: 1—1
- SoloRound—Round: 1—1
- MandatorySoloRound—SoloRound: 1—1
- SoloRound—Player (solo): 1—1
