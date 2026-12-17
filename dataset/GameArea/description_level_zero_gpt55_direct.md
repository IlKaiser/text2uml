## Classes

GameArea — name:String.  
GameElement — x:long, y:long, position values in it, visibilities ignored.  
GamePiece — game piece.  
Shape — GameElement subtype.  
Object — GameElement subtype.  
Opponent — GameElement subtype, boss role possible.  
Enemy — lives:int, kill action, visibilities ignored.

## Relationships

GameArea to GameElement — consistsOf, 1 -> 1..*, at least one element in it.  
GameArea to GamePiece — consistsOf, 1 -> 1..2, one or two pieces in it.  
GameElement to Shape/Object/Opponent — generalization, 1 -> 1 subtype per element, alternatives Shape, Object, Opponent.  
Shape to Shape — connectedTo, 1 -> 0..*, any number of other shapes.  
GameArea to Opponent — knownAs, 1 -> 1, role name boss, exactly one opponent known to it as the so-called boss.
