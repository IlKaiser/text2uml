## Classes
- School — name.
- Teacher — first name, last name, email address; works/teaches at schools; possible principal.
- Student — first name, last name; attends classes.
- Room — school component; variants: Classroom, OtherRoom.
- Classroom — room type, name, capacity.
- OtherRoom — room type, name, size specification in square meters (e.g., gym).
- ClassGroup — name (e.g., 5a).

## Relationships
- School–Student, it 1 -> 0..*, they -> 1 (exactly one school).
- School–Teacher, it 1 -> 0..*, they -> 0..3 (work/teach there; hours per teaching link known).
- School–Teacher, principal role, it -> 1, they -> 0..1, chosen from among its teachers.
- School–Room, it 1 -> large number (composition; school consists of them).
- Room–Classroom, generalization (it can be this subtype).
- Room–OtherRoom, generalization (it can be this subtype).
- ClassGroup–Student, it 1 -> 10..31, they -> 1 (exactly one class group).
- ClassGroup–Classroom, it 1 -> 1, that -> 1 (exactly one assignment both ways).
