## Classes
- School: name
- Person: firstName, lastName
- Teacher (Person): email
- Student (Person)
- Room: name
- Classroom (Room): capacity
- OtherRoom (Room): size sqm — gym
- ClassGroup: name (5a)

## Relationships
- Student attends exactly 1 School
- TeacherAssignment: Teacher teaches ≤3 Schools; hours
- School has exactly 1 principal (Teacher); Teacher principal of ≤1 School
- School consists of many Rooms
- ClassGroup has 10–31 Students; Student in exactly 1 ClassGroup
- ClassGroup ↔ Classroom 1:1
