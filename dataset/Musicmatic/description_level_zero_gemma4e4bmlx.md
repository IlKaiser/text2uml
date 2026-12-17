Classes
Song — title, year, length, genre
Artist — name (unique), dateOfBirth, URL
User — ID (unique), name, address
RegularUser — (inherits from User)
BusinessUser — (inherits from User), VATNumber
Single — (type of content)
Hit — trackNumber
Album

Relationships
Song 1 -> 1 Artist (belongs to exactly one artist, combination with its name is unique)
Artist 1 -> 0..* Song (has many songs)
User 1 -> 0..1 RegularUser (is a regular user)
User 1 -> 0..1 BusinessUser (is a business user)
Album 1 -> 1..* Hit (consists of multiple hits)
Hit 1 -> 0..1 Album (has a track number in its album)
BusinessUser uploads individual songs (only singles or hits)
RegularUser buys singles directly
a User composes an Album (of multiple hits)
an Album can be turned into a suggestion to other RegularUsers
