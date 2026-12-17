### Classes
GameArea — name (String)
GameElement — x (long), y (long)
Shape — (none)
Object — (none)
Opponent — (none)
Enemy — lives (int)
GamePiece — (none)

### Relationships
GameArea (1 -> 1..*) contains GameElement, determining its position via x and y values.
GameArea (1 -> 1..2) holds GamePiece, (alongside it).
GameElement (1 -> 1..*) specializes into Shape, Object, or Opponent, (variants of it).
Shape (0..* -> 0..*) links to it, (connections unrestricted).
GameArea (1 -> 1) recognizes Opponent, (boss role assigned to it).
Enemy (1 -> 1) maintains lives, (destruction permitted for it).
