## Classes
- Song: title, year, length, genre; unique(Song+Artist)
- Artist: name(unique), date of birth, URL
- User: ID(unique), name, address
- RegularUser
- BusinessUser: VAT number
- Single
- Hit
- Album
- Suggestion

## Relationships
- Song belongs to exactly one Artist
- User supertype of RegularUser, BusinessUser (overlapping)
- BusinessUser uploads Song
- Song is Single or Hit
- RegularUser buys Single
- Album composed of Hits, track number per Hit
- RegularUser composes Album
- Album turned into Suggestion for RegularUser
