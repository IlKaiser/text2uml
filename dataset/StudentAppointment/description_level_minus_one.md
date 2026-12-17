## Classes
- Student
- TeachingAssistant (TA)
- Course
- Appointment: one Course, one TA
- CourseSubscription

## Relationships
- Student registered CourseSubscription Course
- TA teaches Course
- Student requests Appointment (if registered)
- TA provides help Appointment (only Course taught)
- Appointment for one Course, one TA of that Course
