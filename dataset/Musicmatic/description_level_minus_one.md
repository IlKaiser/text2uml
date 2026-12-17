## Classes
- Song: title, year, lenght, genre; unique(song+artist)
- Artist: name(PK), birthdate, URL website
- Single (Song)
- Hit (Song): tracknumber
- User: userid(unique), name, address
- regularuser (User)
- businessuser (User): vatnumber
- Album

## Relationships
- Song belongs to exactly one Artist
- Song classified Single or Hit
- businessuser uploads individual Songs
- regularuser buys Single
- Album composed of Hits (no singles)
- regularuser composes Album
- Album→suggestion to similar regularusers (purchasing behavior)
- User overlapping regularuser/businessuser
