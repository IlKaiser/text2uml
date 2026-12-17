## Classes
- WebPortal: version number, url address
- Building: id(unique), name, energy class(A/B/C/D), address, year of construction
- Entry: name; publiclyReleased(optional)
- TextualInformation
- NumericalEntry: floatValue, unit(freeText)
- Image: file name; profilePhoto flag
- User: user name(unique), email address, password
- Administrator: id card number
- Comment

## Relationships
- WebPortal 1 — catalog 0..* Building
- User(owner) 1 — owns 0..* Building
- Building 1 — has 0..* Entry
- Entry 1 — generalizes 1 TextualInformation
- Entry 1 — generalizes 1 NumericalEntry
- Building 1 — has 0..* Image; 1 profilePhoto Image
- User 1 — registers 0..* WebPortal
- User 1 — creates/manages 0..* Building
- User 1 — comments 0..* Building
- Comment 0..* — on 1 Building
- Administrator 1 — generalizes 1 User
- Administrator 1 — sets up 0..* User
- Administrator 1 — deletes 0..* Comment

## Use Cases (Visitor, User, Administrator)
- Visitor: Register, FullTextSearch
- User(extends Visitor): Login, CreateBuilding, ManageEntries, ReleaseEntryPublicly, CommentOnBuilding
- Administrator(extends User): SetupUserAccount, ActivateUser, DeleteComment
- Register «include» EmailConfirmation, UsernameUniquenessCheck
