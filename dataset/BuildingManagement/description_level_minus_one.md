## Classes
- WebPortal: versionnumber, URL
- Building: ID(unique), name, energyclass(A,B,C,D), address, yearofconstruction
- EntryGroup
- Entry: name/label, value; public(optional)
- TextEntry: textual info
- NumericEntry: floatingpoint value, unit(freetext)
- Image: filename; profilepicture
- User: username(unique), email, password; activated
- Administrator(special User): idcardnumber
- Comment
- Visitor

## Relationships
- WebPortal catalog of Building
- Building owner=User
- User adds Entry(in EntryGroup) to Building
- TextEntry, NumericEntry generalize Entry
- Building has Images, one profilepicture
- Visitor registers as User; username uniqueness check, email confirmation link
- Administrator sets up useraccount, activates User (email)
- User login; create Building, manage Entry, comment others' Building
- Visitor full-text search Building
- Administrator deletes Comment
- Administrator generalizes User
