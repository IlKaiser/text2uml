## Classes
- University — total employee count.
- Faculty — name.
- Institute — name, address.
- Employee — social security number, name, email address.
- ResearchStaff — Employee subtype.
- AdministrativeStaff — Employee subtype.
- ResearchAssistant (RA) — ResearchStaff subtype, field of research.
- Lecturer — RA role for course-teaching RAs.
- Project — name, start date, end date.
- Course — unique number (ID), name, weekly duration in hours.

## Relationships
- University — Faculty, 1 -> 1..* (several faculties, composition).
- Faculty — Institute, 1 -> 1..* (various institutes, composition).
- University — Employee, 1 -> 0..* (its employees, total count known).
- Faculty — Employee, 1 -> 1 (dean role, headed-by relation, its dean as university employee).
- Employee — ResearchStaff, 1 -> 0..1 (specialization, research-staff distinction).
- Employee — AdministrativeStaff, 1 -> 0..1 (specialization, administrative-staff distinction).
- ResearchStaff — ResearchAssistant, 1 -> 0..1 (specialization, RA category).
- ResearchAssistant — Institute, 1 -> 1..* (assignment, at least one institute per RA).
- ResearchAssistant — Project, 1 -> 0..* (project involvement, hours per RA-project involvement).
- ResearchAssistant — Course, 1 -> 0..* (teaching, some RAs only, Lecturer role).
