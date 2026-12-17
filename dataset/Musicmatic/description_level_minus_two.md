## Classes
- Musicmatic: website, database; students, economists
- Song: title, year, length, genre; unique(song+artist)
- Artist: name(ID), date of birth, URL/website(Wikipedia), additional information
- Single: Song
- Hit: Song
- Album
- people/User: ID(unique), name, address
- Regular user: buys music
- Business user: VAT number; uploads content
- Suggestion

## Relationships
- Song belongs to exactly one Artist
- Business user uploads individual Songs(Single/Hit)
- Regular user buys Single
- Album composed of multiple Hits(no Singles); track number=Hit position
- Regular user composes Album
- Album→Suggestion to Regular users(similar purchasing behavior)
- User both Regular and Business at different times(overlapping)
