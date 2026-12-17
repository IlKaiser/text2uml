## Classes
- Student — registered courses list.
- TeachingAssistant — teaching courses list.
- Appointment — specific course, assigned teaching assistant.

## Relationships
- Student to Appointment (1 -> 0..*), a student can request an appointment only for registered courses.
- TeachingAssistant to Appointment (1 -> 0..*), a teaching assistant can provide help only for courses they teach.
- Appointment to TeachingAssistant (1 -> 1), an appointment is always with one specific assistant for one course.
