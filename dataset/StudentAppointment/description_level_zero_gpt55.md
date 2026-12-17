## Classes
- Student — it follows/registers for courses; it asks questions about them; it requests appointments; it is part of their student(s) side.
- Course — it is a followed/registered subject; it is taught by TAs; it scopes questions/help; it is a single appointment topic.
- TeachingAssistant — it is a TA; it teaches courses; it provides help only for them; it is the particular assistant in appointments.
- Appointment — it records a TA and student(s); it supports question/help requests; it has one specific course; it has one particular assistant.
- System — it manages high appointment demand; it tracks every appointment.

## Relationships
- Student — Course, 0..* -> 0..* (it follows/registers for them; its questions about them; its appointment request eligibility, registered ones only).
- TeachingAssistant — Course, 0..* -> 0..* (it teaches them; its help provision, taught ones only).
- Student — Appointment, 0..* -> 1..* (it requests them; it uses them for questions; each has one or more of them).
- Course — Appointment, 0..* -> 1 (it is their topic; each has only one specific one; requester registration required for it).
- TeachingAssistant — Appointment, 0..* -> 1 (it is their assistant/help provider; each has one particular one; it must be TA for its course).
- System — Appointment, 1 -> 0..* (it tracks every one; its purpose, high-demand management).
