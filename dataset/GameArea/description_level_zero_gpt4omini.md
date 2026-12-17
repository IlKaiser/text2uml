## Classes
GameArea — name: String, consists of at least one GameElement, one or two GamePieces.  
GameElement — x: long, y: long, can be a Shape, Object, or Opponent.  
Shape — can connect to many other Shapes (0..*).  
Object — no specific attributes listed.  
Opponent — lives: int, can be killed, exactly one known as the boss.

## Relationships
GameArea 1 -> 1..* GameElement (consists of at least one).  
GameElement 1 -> 1..* Shape (can be a Shape).  
Shape 0..* -> 0..* Shape (can connect to many).  
GameArea 1 -> 1 Opponent (exactly one known as the boss).  
Opponent 1 -> 0..* GameElement (is a type of GameElement).
