## Classes

- WebPortal — versionNumber, URL (e.g., http://www.ebuntu-nrw.org), building catalog, registration support, username-uniqueness check, email confirmation-link check, activation email notification, full-text building search.
- Catalog — buildings, energy information.
- Building — uniqueID, name, energyClass (A/B/C/D), address, yearOfConstruction, owner, additional entries, images, profile photo.
- AdditionalEntry — name, optional publicRelease flag (also non-registered visitors of respective portal).
- TextualEntry — textualInformation, AdditionalEntry specialization.
- NumericEntry — floatingPointNumber, unit (freely definable text), AdditionalEntry specialization.
- Image — fileName, profilePhoto role possible.
- Visitor — site visitor, non-registered possible, registration, full-text search.
- User — uniqueUserName, emailAddress, password, activated status, login, create buildings, manage own building entries, comment on other users’ buildings.
- Administrator — IDCardNumber, special user, account setup, comment deletion.
- Comment — author, target building.
- ConfirmationLink — email-address correctness confirmation during registration.
- UMLTask — class diagram, actor-use-case assignment, 10 meaningful use cases sufficient, generalization, meaningful use-case relationships where possible.

## Relationships

- WebPortal to Catalog, 1 -> 1, provides it as a catalog of buildings with energy information.
- Catalog to Building, 1 -> 0..*, contains them as portal catalog entries.
- WebPortal to Visitor, 1 -> 0..*, site access, registration possible, full-text search available to all site visitors.
- Visitor to User, 1 -> 0..1, registration as user account.
- WebPortal to User, 1 -> 0..*, user setup for the portal, unique user name constraint, activation email after username check, confirmation link, administrator setup complete, login enabled.
- User to Administrator, 1 -> 0..1, Administrator as special User with extra ID card number.
- User to Building, 1 -> 0..*, ownership, building creation after login, each Building has exactly 1 owner.
- Building to AdditionalEntry, 1 -> 0..*, owner addition and management, each entry has a name.
- AdditionalEntry to TextualEntry, 1 -> 0..1, specialization, XOR NumericEntry.
- AdditionalEntry to NumericEntry, 1 -> 0..1, specialization, XOR TextualEntry, unit as freely definable text.
- AdditionalEntry to Visitor, 0..* -> 0..*, public visibility only via optional owner release, audience also non-registered visitors of respective portal.
- Building to Image, 1 -> 1..*, image set, exactly 1 image in its set has profilePhoto role, every image has fileName.
- User to Comment, 1 -> 0..*, authoring after login, target owner ≠ author.
- Building to Comment, 1 -> 0..*, comments on other users’ buildings.
- Administrator to User, 1 -> 0..*, administrative account setup during registration.
- Administrator to Comment, 1 -> 0..*, administrative comment deletion.
- WebPortal to ConfirmationLink, 1 -> 0..*, email-address correctness check during registration.
- Visitor to Building, 0..* -> 0..*, full-text search for corresponding buildings in the system.
