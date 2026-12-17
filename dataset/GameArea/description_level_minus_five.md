## Classes
- GameArea: name:String
- GameElement: x:protected long, y:private long
- Shape
- Object
- Opponent: lives:protected int, killable

## Relationships
- GameArea 1 — consists of — GameElement 1..*
- GameArea 1 — GamePiece 1..2
- Shape 1 — inherit — GameElement 1
- Object 1 — inherit — GameElement 1
- Opponent 1 — inherit — GameElement 1
- Shape 0..* — connected to — Shape 0..*
- GameArea 1 — boss — Opponent 1
