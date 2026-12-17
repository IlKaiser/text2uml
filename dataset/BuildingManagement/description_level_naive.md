## Web Portal Specification

**Web Portal**
Each web portal has a version number and a URL address (e.g., "http://www.ebuntu-nrw.org"). It provides a catalog of buildings together with their energy information.

**Building**
A building has:
- a unique ID
- a name
- an energy class (A, B, C, or D)
- an address
- a year of construction

Each building is assigned to one user as its owner. A building also has a number of images, exactly one of which serves as the profile photo.

**Additional Entry**
The owner can add additional entries to their buildings. Each entry has a name and holds one of the following:
- textual information, or
- a floating-point number with a unit (the unit being freely definable text).

The owner may optionally make any additional entry public, so that even unregistered visitors of the web portal can see it.

**Image**
Each image is stored with a file name.

**User**
A visitor can register with a web portal as a user, providing:
- a unique user name
- an email address
- a password

Registration involves two parallel processes:
1. The system verifies that the user name is unique and confirms the email address by sending a confirmation link.
2. An administrator sets up the user for the web portal.

When both processes are complete, the system automatically emails the user to confirm activation, after which the user can log in.

Once logged in, a user can:
- create buildings
- manage the entries of their own buildings
- comment on other users' buildings

Any visitor (registered or not) can search for buildings using a full-text search.

**Administrator**
An administrator is a special kind of user. In addition to the standard user information, an administrator's ID card number is stored. Administrative functions include:
- setting up user accounts
- deleting comments

---

## Modeling Task

Based on the description above:

1. **Create a UML class diagram**, capturing all classes, attributes, relationships, and cardinalities.
2. **Create a use case diagram**, assigning use cases to the appropriate actors.
   - Ten meaningful use cases are sufficient for evaluation.
   - Apply **generalization** where appropriate.
   - Where possible, model meaningful relationships (e.g., «include», «extend») between use cases.
