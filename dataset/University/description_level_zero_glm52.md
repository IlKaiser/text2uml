## Classes

- **University** — total number of employees
- **Faculty** — name
- **Institute** — name, address
- **Employee** — social security number, name, email address (subtypes: research staff, administrative staff)
- **Dean** — Employee role (heads a Faculty)
- **ResearchAssistant (RA)** — field of research (subtype of research staff, can act as Lecturer)
- **AdministrativeStaff** — subtype of Employee
- **Project** — name, start date, end date
- **Course** — unique number (ID), name, weekly duration in hours
- **Lecturer** — RA role (teaches courses)

## Relationships

- University consists of Faculties (1 -> 0..*); they are made up of Institutes (1 -> 0..*).
- Faculty is headed by Dean (1 -> 1); he is an Employee of the University.
- RA is assigned to at least one Institute (1 -> 1..*).
- RA can be involved in Projects for a certain number of hours (0..* -> 0..*, with hours).
- Some RAs teach Courses (0..* -> 0..*); they are referred to as Lecturers.
