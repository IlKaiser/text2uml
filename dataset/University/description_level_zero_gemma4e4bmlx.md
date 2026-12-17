Classes
University — total number of employees
Faculty — name
Institute — name, address
Employee — social security number, name, email address
Research Assistant (RA) — field of research
Project — name, start date, end date
Course — ID, name, weekly duration in hours

Relationships
A University 1 -> 0..* Faculties.
Each Faculty is headed by an Employee (a Dean) 1 -> 1.
Institutes are part of a Faculty 0..* -> 1 its.
RAs are assigned to at least one Institute 1 -> 1..*.
Some RAs relate to Projects 0..* -> 0..*, noting the required duration.
Some RAs teach Courses 0..* -> 0..*.
