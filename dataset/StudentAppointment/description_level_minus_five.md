## Classes
- Student
- TeachingAssistant (TA)
- Course
- Appointment

## Relationships
- Student 1..* registered Course 0..*
- TeachingAssistant 1..* teaches Course 0..*
- Appointment 0..* for Course 1
- Appointment 0..* with TeachingAssistant 1
- Appointment 0..* has Student 1..*
