## Classes
- School — name, principal (Teacher)
- Teacher — first name, last name, email address
- Student — first name, last name, class group (ClassGroup)
- ClassGroup — name, students (10 -> 31), classroom (Classroom)
- Classroom — name, capacity
- Room — name, size in square meters

## Relationships
- School, 1 -> 1 principal (chosen from Teachers)
- Student, 1 -> 1 School (attends)
- Teacher, 1 -> 0..3 Schools (teaches, hours known)
- ClassGroup, 1 -> 1 Classroom (assigned)
- Classroom, 1 -> 1 ClassGroup (assigned)
- Student, 1 -> 1 ClassGroup (in)
