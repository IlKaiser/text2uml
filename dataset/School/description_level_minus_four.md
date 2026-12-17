## Classes
- School: name
- Person (abstract): first name, last name
- Teacher: email
- Student
- Room: name
- Classroom: name, capacity
- OtherRoom: name, size sqm (e.g. gym)
- ClassGroup: name (e.g. 5a)

## Relationships
- Teacher–School: teaches max 3, hours; principal exactly 1 per school, principal of only 1
- Student–School: attends exactly 1
- School–Room: consists of many
- Classroom, OtherRoom subtypes Room
- Teacher, Student subtypes Person
- Student–ClassGroup: 10..31 per group, in exactly 1
- ClassGroup–Classroom: exactly 1 each way
