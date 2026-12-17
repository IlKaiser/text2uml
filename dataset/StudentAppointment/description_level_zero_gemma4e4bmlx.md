Classes
Student — student(s)
Course — course
Teaching Assistant — assistant
Appointment — appointment

Relationships
Student, 1 -> 0..* Appointment (requesting help), Student, 1 -> 0..* Course (being registered for it)
Teaching Assistant, 1 -> 0..* Appointment (providing service), Teaching Assistant, 1 -> 0..* its Courses (teaching them)
Appointment, 1 -> 1 Course (for a single specified course)
It, 1 -> 1 Teaching Assistant (with one particular assistant)
