## Classes

- **Student** — asks questions about courses, requests appointments, registered for courses.
- **Course** — followed by students, taught by teaching assistants.
- **TeachingAssistant (TA)** — provides help for courses it teaches.
- **Appointment** — links one or more students with one TA for one specific course.

## Relationships

- Student registered for Course (0..* -> 0..*), a constraint that a student can only request an appointment for a course if it is registered for it.
- TeachingAssistant teaches Course (0..* -> 0..*), a constraint that a TA can only provide help for courses it teaches.
- Appointment involves Student(s) (1 -> 1..*), one particular TeachingAssistant (1 -> 1), and one specific Course (1 -> 1), the TA being the TA for that course.
