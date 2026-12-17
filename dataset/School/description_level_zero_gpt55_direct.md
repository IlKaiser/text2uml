## Classes

- School — name.
- Student — first name, last name.
- Teacher — first name, last name, email address.
- Room — name, school room.
- Classroom — Room subtype, capacity.
- OtherRoom — Room subtype, size specification in square meters, e.g., gym.
- ClassGroup — name, e.g., 5a.

## Relationships

- School — Student, 1 -> 0..* (they attend exactly one school).
- Teacher — School, 0..3 -> 1..* (they teach/work there; hours known per teaching relationship).
- School — Teacher, 1 -> 0..1 (principal role; principal ∈ its teachers).
- School — Room, 1 -> many (it consists of a large number of rooms).
- Room — Classroom, generalization (N/A multiplicity; classroom is a room).
- Room — OtherRoom, generalization (N/A multiplicity; other room is a room).
- ClassGroup — Student, 1 -> 10..31 (they form it; each student in exactly one class group).
- ClassGroup — Classroom, 1 -> 1 (one-to-one assignment, vice versa).
