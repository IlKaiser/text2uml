## Classes
- University: total number of employees
- Faculty: name
- Institute: name, address
- Employee: social security number, name, email address
- Dean
- ResearchStaff
- AdministrativeStaff
- ResearchAssistant: field of research
- Lecturer
- Project: name, start date, end date
- Course: ID, name, weekly duration

## Relationships
- University consists of Faculty
- Faculty made up of Institute
- Faculty headed by Dean
- Dean is Employee
- Employee is ResearchStaff or AdministrativeStaff
- ResearchStaff is ResearchAssistant
- ResearchAssistant assigned to ≥1 Institute
- ResearchAssistant involved in Project (hours)
- ResearchAssistant teaching is Lecturer
- Lecturer teaches Course
