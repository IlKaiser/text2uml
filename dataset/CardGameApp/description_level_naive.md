# Card Game App — Data Structure Specification

**General:** Every object has a unique ID attribute that ensures it can be found.

**Game:** A game consists of 4 players, one deck of cards, and one scoring table.

**Deck:** A deck contains up to 48 cards.

**Card:** Each card has a suit (diamonds, hearts, spades, or clubs) and a comparison method for card height that returns *lower*, *equal*, or *higher*.

**Scoring Table:** A scoring table consists of any number of rounds.

**Round:** Each round records its winning players and its point value. A round may be a jack round, a solo round, both, or neither.

**Solo Round:** A solo round has exactly one solo player and one type of solo: a trump, jack, or queen solo. A mandatory solo round is a special case of a solo round.
