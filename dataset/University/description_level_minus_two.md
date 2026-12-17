## Classes
- University: total employees
- Faculty: name
- Institute: name, address
- Employee: SSN, name, email
- Dean (Employee)
- Research staff / Administrative staff
- RA (Research staff): field_of_research; subtype Lecturer
- Project: name, start, end date
- Course: number(ID,unique), name, weekly_duration_hours

## Relationships
- University consists of Faculties; made up of Institutes
- Faculty headed by Dean
- RA assigned to ≥1 Institute
- RA involved in Project (hours)
- Lecturer (RA) teaches Course
