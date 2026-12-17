## Classes
- Song: title, year, length, genre; unique(song+artist)
- Single (Song)
- Hit (Song)
- Artist: name (ID), date of birth, URL
- User: ID (unique), name, address
- regular user (User)
- business user (User): VAT number
- Album

## Relationships
- Song belongs to exactly one Artist
- Song: Single or Hit
- business user uploads individual Song
- regular user buys Single
- regular user composes Album of multiple Hits (no singles); track number = hit position
- Album → suggestion to regular users with similar purchasing behavior
- User is regular user and business user
