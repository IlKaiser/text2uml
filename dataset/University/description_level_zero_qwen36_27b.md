### Classes
University — total employee count
Faculty — name
Institute — name, address
Dean — university employee role
Employee — social security number, name, email address, staff type (research/administrative)
ResearchAssistant — field of research, lecturer status
Project — name, start date, end date, assigned hours
Course — ID, name, weekly duration in hours

### Relationships
University (1 -> 0..*) Faculty, it (with several of them).
it (1 -> 0..*) Institute, each (with various of them).
it (1 -> 1) Dean, it (with one).
it (1 -> 1) Employee, it (holding that role at the university).
University (1 -> 0..*) it, it (with a tracked total count).
Institute (1 -> 0..*) ResearchAssistant, they (attached to at least one of them).
they (0..* -> 0..*) Project, they (working on them for a certain hour count).
they (0..* -> 0..*) Course, they (with some under a lecturer title).
