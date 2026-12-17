## Classes

- **GameArea** — name: String
- **GameElement** — x: long, y: long (determine its position in game area)
- **Shape** — specialization of GameElement
- **Object** — specialization of GameElement
- **Opponent** — specialization of GameElement
- **GamePiece** — (one or two per game area)
- **Enemy** — lives: int, can be killed

## Relationships

- GameArea consists of GameElement (1 -> 1..*, association name: "consists of")
- It also has GamePiece (1 -> 1..2)
- It knows exactly one Opponent as boss (1 -> 1, role name: boss)
- GameElement generalizes to Shape, Object, Opponent (disjoint specialization)
- Shape connected to any number of other Shapes (0..* -> 0..*, association name: "connected to")

## Modeling Notes

- Use at least one role name (boss) and at least one association name (consists of, connected to)
- No setters or getters needed
- Ignore visibilities
- Write classes game element, shape, object, opponent in DEX textual syntax
