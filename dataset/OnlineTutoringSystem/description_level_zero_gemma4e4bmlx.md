Classes
Student — name, email address
Tutor — name, email address, bank account
Subject — type
TutoringSession — date, time, price, availability
Request — target date and time

Relationships
A Tutor may also be a Student.
Tutors -> Subjects (1 -> 0..*), offering expertise levels and hourly prices in them.
Students -> Requests (1 -> 0..*), making requests for offers by specifying the required level.
Requests <-> Tutors (1 -> 1), suggesting a target date and time which they may confirm or re-offer.
TutoringSessions -> Subjects (1 -> 1).
A Student pays for its session after it concludes, using a credit card or wire transfer.
TutoringSessions may be cancelled by either student or tutor, resulting in penalties if the student cancels less than 24 hours prior to the session.
Tutors are awarded monthly based on performance in each subject.
