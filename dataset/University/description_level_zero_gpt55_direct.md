## Classes

- University — totalNumberOfEmployees.
- Faculty — name.
- Institute — name, address.
- Employee — socialSecurityNumber, name, emailAddress.
- ResearchStaff — Employee category.
- AdministrativeStaff — Employee category.
- ResearchAssistant — fieldOfResearch, RA role.
- Dean — Employee role, faculty-head role.
- Lecturer — RA role for course teaching.
- Project — name, startDate, endDate.
- Course — uniqueNumber (ID), name, weeklyDurationHours.

## Relationships

- University — Faculty, 1 -> 2..* (several faculties, composition).
- Faculty — Institute, 1 -> 1..* (various institutes, composition).
- University — Employee, 1 -> 0..* (employees, total count known).
- Faculty — Dean, 1 -> 1 (faculty head).
- Dean — Employee, 1 -> 1 (university employee role).
- ResearchStaff — Employee, 1 -> 1 (specialization).
- AdministrativeStaff — Employee, 1 -> 1 (specialization).
- ResearchAssistant — ResearchStaff, 1 -> 1 (specialization).
- ResearchAssistant — Institute, 1 -> 1..* (assignment, at least one institute).
- ResearchAssistant — Project, 1 -> 0..* (project involvement, hours per RA-project link).
- ResearchAssistant — Lecturer, 1 -> 0..1 (role for RAs with courses).
- Lecturer — Course, 1 -> 1..* (teaches).
