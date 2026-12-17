## Classes
- StudentGroup — economist students, Spotify-success attraction, Musicmatic build initiative/ownership, database-specificity gap, UML class diagram request.
- Spotify — successful music service reference.
- Musicmatic — students' music streaming website, large song catalog, people user base.
- UMLClassDiagramRequest — requested database/UML design artifact.
- Song — title, year, length, genre; duplicate-title allowance; song+artist uniqueness; Single/Hit category.
- Artist — name (unique identifier), dateOfBirth, infoWebsiteURL (additional information URL, e.g., Wikipedia).
- User — ID (unique), name, address; RegularUser/BusinessUser flexible roles across occasions.
- RegularUser — User role/type, music buyer, single/album downloader example.
- BusinessUser — User role/type, content delivery/upload role, individual-song upload limit, VAT number, self-made-song uploader example.
- Single — Song category, direct purchase item.
- Hit — Song category, album item, non-Single.
- Album — RegularUser composition, multiple Hit entries only, trackNumber per Hit position, optional suggestion source.

## Relationships
- It (Spotify) — they (StudentGroup), 1 -> 1, success-attraction source for them.
- They (StudentGroup) — it (Musicmatic), 1 -> 1, website build intention and ownership.
- They (StudentGroup) — it (UMLClassDiagramRequest), 1 -> 1, database-specificity gap, request to create it.
- It (Musicmatic) — they (Song), 1 -> 0..*, large catalog availability through its website.
- It (Musicmatic) — they (User), 1 -> 0..*, people user base, stored data: unique ID/name/address.
- They (Artist) — they (Song), 1 -> 0..*, each Song belonging to exactly one Artist; Artist.name unique; Song+Artist unique; duplicate Song.title possible.
- They (User) — they (RegularUser, BusinessUser), 1 -> 1..2 roles, exactly two user types, overlap allowed across occasions (regular: single/album download; business: self-made-song upload).
- They (BusinessUser) — they (Song), 1 -> 0..*, content delivery/upload action, target = individual songs only.
- They (Song) — they (Single, Hit), 1 -> 1 category, complete exclusive classification (either Single or Hit).
- They (RegularUser) — they (Single), 0..* -> 0..*, direct buy and download action.
- They (RegularUser) — they (Album), 1 -> 0..*, compose action, their album ownership/source.
- They (Album) — they (Hit), 1 -> 2..*, composition entries, no Single entries, association attribute trackNumber (position of Hit in Album).
- They (RegularUser) — they (Album), 0..* -> 0..*, download action.
- They (Album) — they (RegularUser), 0..* -> 0..*, optional suggestion conversion, recipients = other regular users (similar purchasing behavior).
