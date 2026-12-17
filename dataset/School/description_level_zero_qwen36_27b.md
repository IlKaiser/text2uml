### Classes
School — name
Teacher — first name, last name, email address
Student — first name, last name
Principal — role of Teacher
Room — name, size (square meters)
Classroom — name, capacity
ClassGroup — name (e.g., 5a)

### Relationships
Students (1 -> 1) attend a School, first and last names (recorded) for them.
Teachers (0..3 -> 0..*) work at Schools, email addresses plus first and last names (recorded) for them.
Teaching links (1 -> 0..*) connect Teachers to Schools, tracking hours per assignment.
Schools (1 -> 1) appoint a Principal, it (selected) from Teachers.
Teachers (0..1 -> 0..*) serve as Principals, one school leadership limit (applied) to them.
Schools (1 -> 0..*) contain Rooms, capacity or square meter size (recorded) for each type.
ClassGroups (1 -> 10..31) enroll Students, single group membership (enforced) for them.
ClassGroups (1 -> 1) occupy Classrooms, name and size specifications (kept) for all spaces.
