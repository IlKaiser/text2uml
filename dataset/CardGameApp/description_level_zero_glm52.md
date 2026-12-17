## Classes

- Game — unique ID, 4 players, one deck, one scoring table
- Player — unique ID
- Deck — unique ID, up to 48 cards
- Card — unique ID, suit (diamonds, hearts, spades, clubs), comparison method for card height (returns lower, equal, or higher)
- ScoringTable — unique ID, any number of rounds
- Round — unique ID, winning players, point value
- JackRound — subtype of Round
- SoloRound — subtype of Round, one solo type (trump, jack, or queen), exactly one solo player
- MandatorySoloRound — subtype of SoloRound (special case)

## Relationships

- Game contains 4 Players (1 -> 4), one Deck (1 -> 1), one ScoringTable (1 -> 1).
- It holds up to 48 Cards (1 -> 0..48).
- ScoringTable contains any number of Rounds (1 -> 0..*).
- Each has winning Players (1 -> *) and a point value.
- A Round can be both a JackRound and a SoloRound.
- It is a subtype of Round.
- SoloRound is a subtype of Round; it has one solo type (trump, jack, or queen) and exactly one solo Player (1 -> 1).
- MandatorySoloRound is a subtype of SoloRound; it is a special case of it.
