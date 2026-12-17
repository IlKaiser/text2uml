### Classes
WebPortal — version number, URL address, catalog provider
Building — unique ID, name, energy class (A, B, C, D), address, year of construction, catalog item
User — unique user name, email address, password, building owner, account holder
Entry — name, content type (textual or floating point number with unit), public release flag, building attribute
Image — file name, profile photo designation, building attachment
Administrator — ID card number, user account setter, comment deleter, special user
Comment — building reference, user author, deletable record
Visitor — site searcher, potential registrant

### Relationships
WebPortal (1 -> 0..*) catalogs Building (unique ID, name, energy class, address, construction year), it maintains version number and URL address, it hosts the energy information directory.
Building (1 -> 1) assigns User (unique username, email, password) as owner, receiving additional records from its proprietor, it tracks ownership status.
User (1 -> 0..*) creates Entry (name, content type, public flag), it adds data to its owned structures, it manages record visibility.
Building (1 -> 0..*) contains Entry (textual or numeric data), it displays public releases to non-registered visitors, it aggregates building attributes.
Building (1 -> 0..*) attaches Image (file name, profile photo designation), it stores visual records, it designates one record as primary.
Visitor (1 -> 1) registers as User (pending activation), it submits credentials, it receives confirmation link for validation, it triggers uniqueness check.
Administrator (1 -> 0..*) sets up User (active account), it verifies registration, it sends email notification upon completion, it enables login access.
User (1 -> 1) logs into WebPortal (authenticated session), it accesses building creation, it manages entries, it posts comments on other structures.
Visitor (1 -> 0..*) searches Building (full-text query), it executes system queries, it retrieves matching records.
Administrator (1 -> 1) generalizes User (special privileges), it stores ID card number, it performs administrative functions.
User (1 -> 0..*) authors Comment (building reference, author ID), it targets other users' buildings, it generates deletable records.
Administrator (1 -> 0..*) deletes Comment (unauthorized post), it removes site content, it maintains data integrity.
Entry (1 -> 1) specifies content type (textual or floating point number with unit), it allows optional public release, it defines data format.
