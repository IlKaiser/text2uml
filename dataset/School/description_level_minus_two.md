## Classes
- School: name
- Person(abstract): firstName, lastName
- Teacher: email
- Student
- Room(abstract): name
- Classroom: capacity
- OtherRoom/Gym: size(m²)
- ClassGroup: name (e.g. 5a)

## Relationships
- Student attends exactly 1 School
- Teacher teaches ≤3 Schools; number of hours per relationship
- School has 1 Principal (Teacher); Teacher principal of ≤1 School
- School consists of many Rooms
- ClassGroup has 10–31 Students; Student in exactly 1 ClassGroup
- ClassGroup ↔ Classroom 1:1
