## Classes
- Object: ID
- Game
- Player
- Deck: ≤48 Cards
- Card: comparison method(card height→lower/equal/higher); suit=diamonds/hearts/spades/clubs
- Scoreboard/ScoringTable
- Round: winning players, points/point value; roundtype
- doubleround
- JackRound
- SoloRound: typeOfSolo=trump/jack/queen; 1 soloPlayer
- MandatorySoloRound

## Relationships
- Game has 4 Player, 1 Deck, 1 ScoringTable
- Deck contains Cards
- ScoringTable contains any number Rounds
- Round → winning Players
- Round both JackRound and SoloRound
- MandatorySoloRound subtype SoloRound
- all inherit Object
