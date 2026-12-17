Formalize the following textual description of a gamearea. Create a suitable class diagram. Use at least one role name. Use at least one association name. Do not model setters. Do not model getters.

A gamearea has a name. The name has the type String. A gamearea consists of at least one gameelement. A gamearea consists of one or two gamepiece. A gameelement has an x value. The x value has the type protected long. A gameelement has a y value. The y value has the type private long. The x value gives the position in the gamearea. The y value gives the position in the gamearea.

A gameelement is a shape. A gameelement is an object. A gameelement is an opponent. A shape is a gameelement. An object is a gameelement. An opponent is a gameelement. A shape connects to any number of other shape. The gamearea knows exactly one opponent. This opponent is the boss. An opponent has a number of lives. The number of lives has the type protected int. An opponent can be killed.

Write down the class gameelement from your class diagram. Write down the class shape. Write down the class object. Write down the class opponent. Write down their relationships. Use the textual syntax for class diagrams from the DEX tool. Ignore the visibilities.
