## Classes
- GameArea: name String
- GameElement: x protected long, y private long
- Shape
- Object / item
- Opponent / enemy / gamecharacter: lives protected int; kill()

## Relationships
- GameArea consists of ≥1 GameElement, 1..2 game pieces
- GameElement generalizes Shape, Object, Opponent
- Shape connected to * Shape
- GameArea knows 1 Opponent as boss
