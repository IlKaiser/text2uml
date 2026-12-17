## Classes
- Student — course-question asker, followed/registered courses, appointment maker/requester.
- Course — followed/registered subject, question topic, appointment topic, TA assignment.
- TeachingAssistant — TA role, taught courses, help provider only for its taught courses.
- Appointment — tracked record, student(s), one specific course, one particular assistant.
- System — high-demand appointment management, every-appointment tracking.

## Relationships
- Student — Course, 0..* -> 0..*, they follow/register for them; it asks questions about them, its Appointment request for one only via its registration.
- TeachingAssistant — Course, 0..* -> 0..*, they teach them; it provides help only for its taught ones.
- Student — Appointment, 0..* -> 1..*, it makes/requests them; they include student(s).
- TeachingAssistant — Appointment, 0..* -> 1, it has them; they have one particular assistant (TA for their one course).
- Course — Appointment, 0..* -> 1, it has them; they are always for one specific course.
- System — Appointment, 1 -> 0..*, it tracks every one (of a TA and student(s)), high-demand management.
