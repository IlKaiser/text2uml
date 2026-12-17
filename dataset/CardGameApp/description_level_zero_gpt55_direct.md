## Classes

Game — unique ID (findability), German-club card game, 4 players, 1 deck, 1 scoring table.

Player — unique ID (findability), game participant, possible winning player, possible solo player.

Deck — unique ID (findability), up to 48 cards.

Card — unique ID (findability), suit (diamonds/hearts/spades/clubs), card-height comparison method, result (lower/equal/higher).

ScoringTable — unique ID (findability), rounds (any number).

Round — unique ID (findability), winning players, point value, optional jack-round status, optional solo-round status, both statuses possible.

JackRound — unique ID (findability), special case of it.

SoloRound — unique ID (findability), special case of Round, solo type (trump/jack/queen), exactly 1 solo player.

MandatorySoloRound — unique ID (findability), special case of it.

## Relationships

Game — Player, 1 -> 4 (it to exactly 4 of them).

It — Deck, 1 -> 1 (its deck).

It — ScoringTable, 1 -> 1 (its scoring table).

Deck — Card, 1 -> 0..48 (it to up to 48 of them).

ScoringTable — Round, 1 -> 0..* (it to any number of them).

Round — Player, 1 -> unspecified (it to its winning players, exact count not specified).

It — JackRound, 1 -> 0..1 (its optional jack-round classification; solo-round classification coexistence possible).

It — SoloRound, 1 -> 0..1 (its optional solo-round classification; jack-round classification coexistence possible).

SoloRound — Player, 1 -> 1 (it to its solo player).

It — MandatorySoloRound, 1 -> 0..1 (its mandatory-solo special-case classification).
