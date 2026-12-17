**Classes**
Student — registers for courses, requests appointments
Course — followed by students, taught by teaching assistants
Teaching Assistant — teaches courses, provides help
Appointment — tracks teaching assistant and student(s), assigned to one course

**Relationships**
Student, Course (0..* -> 0..*), registration prerequisite for appointment requests, it tracks course following.
Teaching Assistant, Course (1 -> 0..*), teaching assignment prerequisite for help provision, it restricts assistance scope.
Student, Appointment (0..* -> 1), request limited to registered courses, tracking inquiry scheduling.
Teaching Assistant, Appointment (0..* -> 1), assistance limited to taught courses, it manages high demand.
Appointment, Course (1 -> 1), single course assignment, it anchors the session.
Appointment, Teaching Assistant (1 -> 1), single assistant assignment, it designates the helper.
