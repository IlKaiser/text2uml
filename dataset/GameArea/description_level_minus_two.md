## Classes
- GameArea: name type String
- GameElement: x value protected long, y value private long
- Shape
- Object
- Opponent: number of lives protected int; killable

## Relationships
- GameArea consists of ≥1 GameElement, 1–2 GamePiece
- GameElement generalizes Shape, Object, Opponent
- Shape connected to * Shape
- GameArea knows 1 Opponent (role: boss)
- class diagram (DEX textual syntax)
