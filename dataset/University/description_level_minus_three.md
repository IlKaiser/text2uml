## Classes
- University: total number of employees
- Faculty: name
- Institute: name, address
- Employee: social security number, name, email address; subtypes: research staff/administrative staff
- Research assistant (RA): field of research; subtype: Lecturer
- Project: name, start date, end date
- Course: ID, name, weekly duration (hours)

## Relationships
- University consists of Faculties
- Faculty made up of Institutes
- Faculty headed by Dean (Employee)
- RA assigned to ≥1 Institute
- RA involved in Project (hours)
- Lecturer (RA) teaches Course
