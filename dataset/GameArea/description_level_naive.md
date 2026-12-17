---

Model the following description of a game area as a class diagram. Include at least one role name and at least one association name. (Do not model getters and setters.)

- A **GameArea** has a `name` of type String.
- A GameArea consists of at least one **GameElement** and one or two **GamePieces**.
- A GameElement has a position given by `x` (protected long) and `y` (private long).
- Every GameElement is either a **Shape**, an **Object**, or an **Opponent**.
- A Shape can be connected to any number of other Shapes.
- Exactly one Opponent is known to the GameArea as its *boss*.
- An Opponent has `lives` (protected int) and can be killed.

Then, using the DEX tool's textual class-diagram syntax, write down the classes **GameElement**, **Shape**, **Object**, and **Opponent**, together with their relationships (ignore visibilities).
