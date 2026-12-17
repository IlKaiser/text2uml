## Classes
- game area: name: String
- game element: x: protected long, y: private long
- Shape
- Object
- Opponent: lives: protected int; killed()

## Relationships
- game area consists of ≥1 game element, 1..2 game pieces
- game element ← Shape, Object, Opponent
- Shape connected * Shape
- game area knows 1 Opponent as boss (role)
