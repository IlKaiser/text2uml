Classes
Game Area — name: String
Game Element — x: protected long, y: private long
Shape —
Object —
Opponent — lives: protected int

Relationships
Game Area 1 -> 1..* Game Element (consisting of at least one element)
Game Area 1 -> 0..2 Game Element (as game pieces)
Shape 0..* <-> 0..* Shape (connected to any number of others)
Game Area 1 -> 1 Opponent (the boss, exactly one known)
