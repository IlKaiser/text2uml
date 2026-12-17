## Classes
- University: counter (total employees)
- Faculty: name
- Institute: name, address
- Employee: ssno, name, email; subtypes ResearchAssociate, AdministrativeEmployee
- RA (researchassociate): fieldofstudy
- Lecturer
- Project: name, start, end
- Course: ID, name, weekly duration hours

## Relationships
- University consists of Faculty
- Faculty made up of Institute
- Faculty headed by Dean (Employee)
- RA assigned to ≥1 Institute
- participation: RA in Project (hours)
- RA teaching Course = Lecturer
