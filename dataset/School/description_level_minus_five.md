## Classes
- School: name
- Person: firstName, lastName
- Teacher: firstName, lastName, email
- Student: firstName, lastName
- Room: name
- Classroom: name, capacity
- OtherRoom (e.g. gym): name, size(m²)
- ClassGroup: name (e.g. 5a)

## Relationships
- Teacher / Student — generalize Person
- Classroom, OtherRoom — subtypes of Room
- Student 1..* attends School 1
- Teacher 1..* teaches School 0..3; attr: hours
- School 1 principal Teacher 1 (Teacher principal of 0..1 School)
- School 1 consists of Room many
- Student 10..31 form ClassGroup 1
- ClassGroup 1 assigned Classroom 1
