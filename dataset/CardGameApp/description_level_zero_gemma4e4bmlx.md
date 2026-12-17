Classes
Game — ID, deck, scoring table
Player — ID
Deck — ID, cards (up to 48)
Card — ID, suits (diamonds, hearts, spades, clubs), comparison method
ScoringTable — ID, rounds (any number)
Round — ID, winning players, point value
SoloType — ID, type

Relationships
Game 1 -> 4 Player (consisting of four players), Game 1 -> 1 Deck, Game 1 -> 1 ScoringTable.
Deck 1 -> 0..* Card.
ScoringTable 1 -> 0..* Round.
Round 1 -> 1..* Player (winning players).
Round 1 -> 0..1 SoloRound.
SoloRound 1 -> 1 Player, having exactly one solo player; it also has a type of solo.
SoloRound 1 -> 1 SoloType.
