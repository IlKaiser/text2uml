## Classes
- Song {title, year, length, genre}; identified by combination Song+Artist
- Artist {name (unique id), date of birth, URL}
- User {ID (unique), name, address}
- RegularUser (buys music)
- BusinessUser {VAT number} (uploads content)
- Single (subtype of Song)
- Hit (subtype of Song)
- Album

## Relationships
- Artist 1 — Song 1..* (song belongs to exactly one artist)
- User: RegularUser and BusinessUser (a user can be both at different times)
- BusinessUser 1 uploads — Song 1..* (individual songs, classified Single or Hit)
- RegularUser 1 buys — Single 0..*
- Album 1 composed of — Hit 1..* (no singles); Hit has trackNumber (position in album)
- RegularUser 1 — Album 0..* (composes)
- Album 1 turned into — suggestion to RegularUser 0..* (similar purchasing behavior)
