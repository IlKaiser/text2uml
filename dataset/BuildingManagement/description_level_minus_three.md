## Classes
- web portal: version number, url address; catalog
- Building: ID unique, name, energy class(A,B,C,D), address, year of construction
- Entry: name; public release; textual information | floating point number(unit: freely definable text)
- Image: file name; profile photo
- User: user name unique, email address, password
- Administrator: special User, ID card number
- Visitor
- Comment

## Relationships
- portal provides Buildings
- Building owner=User; owner adds Entries, releases Entry publicly to non-registered Visitors
- Building has Images
- Visitor registers User: uniqueness check, email confirmation link, admin sets up account, activation email, log in
- User creates Buildings, manages Entries, comments on others' Buildings
- Visitor full-text search Buildings
- Administrator sets up user accounts, deletes Comments
