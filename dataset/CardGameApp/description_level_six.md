You are designing a card game app for German clubs. You are thinking about the data structure of the system in more detail. The customer gave you a specification of the system.

A Game consists of 4 Players. A Game consists of one Deck of cards. A Game consists of one Scoring Table. A Deck consists of up to 48 Cards. A Card has a comparison method for card height. The comparison method can return lower. The comparison method can return equal. The comparison method can return higher. A Card has a suit. The suit can be diamonds. The suit can be hearts. The suit can be spades. The suit can be clubs.

A Scoring Table consists of any number of Rounds. Each Round contains the winning Players. Each Round contains the point value. A Round can be a Jack Round. A Round can also be a Solo Round. A Mandatory Solo Round is a special case of a Solo Round. A Solo Round has one type of solo. The type of solo can be a trump solo. The type of solo can be a jack solo. The type of solo can be a queen solo. A Solo Round has exactly one solo Player.

Each object has a unique ID attribute. The unique ID attribute ensures that the object can be found.
