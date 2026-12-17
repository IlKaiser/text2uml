## Classes
- CardGameApp — context: German clubs; scope: card-game data-structure design.
- Game — unique ID (lookup key); roles: 4 players, 1 deck, 1 scoring table.
- Player — unique ID (lookup key); roles: game participant, winning player, solo player.
- Deck — unique ID (lookup key); role: card collection, max 48 cards.
- Card — unique ID (lookup key); attributes/operations: suit, compareHeight(), return lower/equal/higher.
- Suit — values: diamonds, hearts, spades, clubs.
- ComparisonResult — values: lower, equal, higher.
- ScoringTable — unique ID (lookup key); role: any-number round collection.
- Round — unique ID (lookup key); attributes/roles: point value, winning players; classifications: jack round possible, solo round possible, both possible.
- JackRound — unique ID (lookup key); role: round classification.
- SoloRound — unique ID (lookup key); attributes/roles: solo type, exactly 1 solo player.
- MandatorySoloRound — unique ID (lookup key); role: SoloRound special case.
- SoloType — values: trump solo, jack solo, queen solo.

## Relationships
- Game — Player, 1 -> 4 (its players).
- It — Deck, 1 -> 1 (its deck).
- It — ScoringTable, 1 -> 1 (its scoring table).
- Deck — Card, 1 -> 0..48 (its cards).
- Card — Suit, 1 -> 1 (its suit value).
- It — ComparisonResult, 1 -> 1 per compareHeight() call (its height-comparison return).
- ScoringTable — Round, 1 -> 0..* (its rounds).
- Round — Player, 1 -> 1..* (its winning players).
- It — JackRound, 1 -> 0..1 (its jack-round classification; reverse = 1).
- It — SoloRound, 1 -> 0..1 (its solo-round classification; reverse = 1; jack + solo classifications together allowed).
- SoloRound — MandatorySoloRound, 1 -> 0..1 (its mandatory special case; reverse = 1).
- It — SoloType, 1 -> 1 (its solo type: trump/jack/queen solo).
- It — Player, 1 -> 1 (its solo player).
