### Classes
Game — unique ID, hosts players, deck, scoring table
Player — unique ID, participates in games, wins rounds, solos rounds
Deck — unique ID, holds cards
Card — unique ID, height comparison method (returns lower, equal, higher), suit (diamonds, hearts, spades, clubs)
ScoringTable — unique ID, tracks rounds
Round — unique ID, records winning players, point value
JackRound — unique ID, type of round
SoloRound — unique ID, holds solo type, solo player
MandatorySoloRound — unique ID, special case of solo round

### Relationships
Game (1 -> 4) connects to Player, assigning it exactly four participants.
Game (1 -> 1) links to Deck (a single collection for it).
Game (1 -> 1) associates with ScoringTable (a single record for it).
Deck (1 -> 0..48) contains Card (up to forty-eight items for it).
ScoringTable (1 -> 0..*) aggregates Round (any number of entries for it).
Round (1 -> 0..*) references Player (winning players for it, alongside a point value).
Round (1 -> 1) specializes into JackRound, SoloRound (both variants for it simultaneously).
SoloRound (1 -> 1) specializes into MandatorySoloRound (a required case for it).
SoloRound (1 -> 1) assigns SoloType (trump, jack, or queen for it).
SoloRound (1 -> 1) designates Player (exactly one participant for it).
Object (1 -> 1) carries ID (unique identification for it).
