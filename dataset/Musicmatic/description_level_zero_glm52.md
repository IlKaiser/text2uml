## Classes

- Song — title, year, length, genre
- Artist — name (unique identifier), date of birth, URL (website with additional info)
- User — ID (unique), name, address
- RegularUser — subtype of User, buys music, downloads singles or albums
- BusinessUser — subtype of User, VAT number, uploads individual songs only
- Single — subtype of Song, directly buyable by regular users
- Hit — subtype of Song, track number in album
- Album — composed of multiple hits (no singles)

## Relationships

- Song belongs to exactly one Artist (0..* -> 1), only the combination of song and artist is unique
- BusinessUser uploads individual Songs (1 -> 0..*)
- Song classified as either Single or Hit (disjoint subtypes)
- RegularUser directly buys Singles (1 -> 0..*)
- RegularUser composes Album (1 -> 0..*)
- Album consists of multiple Hits, no singles (1 -> 1..*), each hit has a track number
- Album (of regular users) suggested to other RegularUsers with similar purchasing behavior (1 -> 0..*)
- User can be RegularUser on some occasions (e.g., downloading a single or album), BusinessUser at other times (e.g., uploading self-made songs), overlapping subtypes
