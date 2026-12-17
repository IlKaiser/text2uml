## Classes
- WebPortal — version number, URL address.
- Building — unique ID, name, energy class (A, B, C, D), address, year of construction, owner (User).
- User — unique user name, email address, password, ID card number (for Administrators).
- Entry — name, type (text or floating point number with unit).
- Image — file name, profile photo (one per Building).

## Relationships
- WebPortal has many Buildings (1 -> 0..*).
- Building is owned by one User (1 -> 1).
- User can add many Entries (1 -> 0..*).
- Entry can be released publicly by its owner (0..1 -> 0..1).
- Building has many Images (1 -> 0..*).
- User can register with one WebPortal (1 -> 1).
- User can create many Buildings (1 -> 0..*).
- User can manage many Entries (1 -> 0..*).
- User can comment on many Buildings (1 -> 0..*).
- Administrator is a special User (1 -> 1).
