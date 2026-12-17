## Classes
- School: name
- Person: first name, last name
- Teacher: email address
- Student
- Room: name
- Classroom: capacity
- OtherRoom (gym): size m²
- class group: name (5a)

## Relationships
- Teacher teaches 1..3 School, hours
- Student attends 1 School
- School has 1 Principal (Teacher); Teacher principal ≤1 School
- School consists of many Room
- Classroom, OtherRoom generalize Room
- class group has 10..31 Student; Student in 1 class group
- class group ↔ Classroom 1-to-1
