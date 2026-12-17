## Classes
- GameArea: name String
- GameElement: x protected long, y private long (position)
- Shape, Object, Opponent (GameElement)
- Opponent: lives protected int; kill()
- GamePiece

## Relationships
- GameArea consists-of GameElement [1..*]
- GameArea consists-of GamePiece [1..2]
- GameElement generalizes Shape, Object, Opponent
- Shape connected Shape [*]
- GameArea knows Opponent [1] role boss
