## Classes
- Game — 4 Players, 1 Deck, 1 Scoring Table.
- Deck — up to 48 Cards.
- Card — comparison method (returns lower, equal, higher), suits (diamonds, hearts, spades, clubs), unique ID.
- Scoring Table — any number of Rounds.
- Round — winning Players, point value, can be a jack round or a solo round.
- Solo Round — one type of solo (trump, jack, queen), exactly one solo Player, unique ID.
- Mandatory Solo Round — special case of Solo Round.

## Relationships
- Game, 1 -> 4 Players (it consists of).
- Game, 1 -> 1 Deck (it consists of).
- Game, 1 -> 1 Scoring Table (it consists of).
- Deck, 1 -> 0..48 Cards (it consists of).
- Scoring Table, 1 -> 0..* Rounds (it consists of).
- Round, 1 -> 0..* Players (it contains winning).
- Round, 1 -> 1 Point Value (it contains).
- Round, 1 -> 0..1 Jack Round (it can be).
- Round, 1 -> 0..1 Solo Round (it can be).
- Solo Round, 1 -> 1 Type of Solo (it has).
- Solo Round, 1 -> 1 Solo Player (it has).
- Mandatory Solo Round, 1 -> 1 Solo Round (it is a special case of).
