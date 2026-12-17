## Classes
- WebPortal: versionNumber, URL; system
- Building: ID(unique), name, energyClass{A,B,C,D}, address, yearOfConstruction; description
- Entry(additional): name; public/released; subtypes TextualEntry(information), NumberEntry(floatingPoint+unit[freeText])
- Image: fileName; profilePhoto
- User: userName(unique), email, password; activated
- Administrator: idCardNumber; generalizes User
- Visitor
- Comment
- UseCase

## Relationships
- WebPortal provides catalog of Building
- Building ownedBy User(owner)
- owner adds Entry to Building; releases Entry publicly to non-registered Visitors
- Building has Images, one profilePhoto
- Visitor registers as User on WebPortal
- registration checks userName uniqueness, email confirmationLink; Administrator sets up account; activation email→login
- User creates Building, manages Entry, comments on other Buildings
- Administrator sets up user accounts, deletes Comment
- Visitor full-text search Building in system
