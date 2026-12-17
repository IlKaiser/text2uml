Classes
Song — title, year, length, genre, unique by artist combination
Artist — date of birth, name, URL, unique by name
User — ID, name, address, switches roles across occasions
RegularUser — buys music
BusinessUser — delivers content, VAT number
Single — direct purchase item
Hit — album component
Album — track number, suggestion capability

Relationships
Song (1 -> 1) Artist, name (unique identifier), its combination (uniqueness guarantee).
Artist (1 -> 0..*) Song, title, year, length, genre (stored within it), each track (assigned to exactly one creator).
User (1 -> 0..*) RegularUser, ID, name, address (recorded for it), music (purchased through this role).
User (1 -> 0..*) BusinessUser, VAT number (attached to it), content (delivered via this role).
BusinessUser (1 -> 0..*) Song, individual tracks (uploaded by it), classification (split into singles or hits).
RegularUser (0..* -> 0..*) Single, direct purchases (made by it), album composition (excluded).
RegularUser (0..* -> 0..*) Album, collections (composed by it), multiple hits (contained within), singles (excluded).
Album (1 -> 0..*) Hit, position (tracked via number in database), stored inside it.
Album (0..* -> 0..*) RegularUser, suggestions (generated from it), similar purchasing behavior (targeted).
