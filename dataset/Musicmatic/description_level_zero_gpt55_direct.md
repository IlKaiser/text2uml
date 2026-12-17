## Classes

- Musicmatic — music streaming website, large song catalog, user base.
- Song — title, year, length, genre; duplicate titles allowed; uniqueness by Song+Artist.
- Artist — name (unique), dateOfBirth, informationURL.
- User — ID (unique), name, address; flexible regular/business roles.
- RegularUser — buy/download music, direct Single purchase, Album download, Album composition.
- BusinessUser — VAT number, content delivery, individual Song upload only.
- Single — Song subtype, direct purchase by RegularUser.
- Hit — Song subtype, Album component only.
- Album — multiple Hits, no Singles, trackNumber per Hit position, RegularUser album, possible Suggestion source.
- Suggestion — Album-based recommendation to other RegularUsers, similar purchasing behavior.

## Relationships

- Musicmatic–Song — Musicmatic 1 -> 0..* Song (large catalog, website availability).
- Musicmatic–User — Musicmatic 1 -> 0..* User (people use it).
- Artist–Song — Artist 1 -> 0..* Song, Song 1 -> 1 Artist (it always has exactly one; Artist.name unique; Song.title duplicates allowed; Song+Artist unique).
- User–RegularUser — User 1 -> 0..1 RegularUser role, RegularUser 1 -> 1 User (one of two user types; overlap with BusinessUser allowed; download Single/Album occasion).
- User–BusinessUser — User 1 -> 0..1 BusinessUser role, BusinessUser 1 -> 1 User (one of two user types; overlap with RegularUser allowed; self-made Song upload occasion).
- BusinessUser–Song — BusinessUser 1 -> 0..* Song (upload action; individual Songs only; content delivery).
- Song–Single — Song 1 -> 0..1 Single, Single 1 -> 1 Song (classification; exclusive with Hit).
- Song–Hit — Song 1 -> 0..1 Hit, Hit 1 -> 1 Song (classification; exclusive with Single).
- RegularUser–Single — RegularUser 0..* -> 0..* Single (direct buy/download).
- RegularUser–Album — RegularUser 1 -> 0..* Album, Album 1 -> 1 RegularUser (compose/download; regular-user album).
- Album–Hit — Album 1 -> 2..* Hit, Hit 1 -> 0..* Album (no Singles; trackNumber stored on the Album-Hit position).
- Album–Suggestion — Album 1 -> 0..1 Suggestion, Suggestion 1 -> 1 Album (regular-user album can become it).
- Suggestion–RegularUser — Suggestion 1 -> 1..* RegularUser, RegularUser 1 -> 0..* Suggestion (targets other RegularUsers; similar purchasing behavior).
