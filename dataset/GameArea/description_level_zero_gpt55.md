## Classes
- GameArea — name:String.
- GameElement — x:long, y:long, its position coordinates in it.
- Shape — its subtype.
- Object — its subtype.
- Opponent — its subtype, enemy, lives:int, kill().
- GamePiece — piece in it.

## Relationships
- GameArea — GameElement, 1 -> 1..*, composition, association `consistsOf`, role `elements`.
- It — GamePiece, 1 -> 1..2, composition, association `consistsOf`, role `pieces`.
- GameElement — Shape, generalization, complete alternative set with Object and Opponent.
- It — Object, generalization, same complete alternative set.
- It — Opponent, generalization, same complete alternative set.
- Shape — itself, 0..* -> 0..*, association `connectedTo`, role `otherShapes`.
- GameArea — Opponent, 1 -> 1, association `knownAs`, opponent-end role `boss`, exactly one.
