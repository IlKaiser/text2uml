## School Management Specification

**School**
- Has a `name`.

**Person** (generalization of Student and Teacher)
- Has a `firstName` and a `lastName`.

**Teacher** (a Person)
- Also has an `email` address.
- Teaches at 0 to 3 schools; each teaching relationship records its number of `hours`.
- May be the principal of at most one school.

**Student** (a Person)
- Attends exactly one school.
- Belongs to exactly one class group.

**Principal relationship**
- Each school has exactly one principal, who must be one of its teachers.

**Room** (generalization of Classroom and other rooms)
- A school contains many rooms.
- **Classroom**: has a `name` and a `capacity`.
- **Other room** (e.g., a gym): has a `name` and a `size` in square meters.

**ClassGroup**
- Has a `name` (e.g., "5a").
- Contains between 10 and 31 students.
- Is assigned to exactly one classroom, and each classroom is assigned to exactly one class group.
