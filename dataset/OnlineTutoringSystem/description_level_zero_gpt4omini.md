## Classes
- OTS — used by students and tutors.
- Tutor — name, email address, bank account, level of expertise, hourly price, weekly availability.
- Student — name, email address.
- TutoringSession — target date, time, price, cancellation policy.

## Relationships
- Tutor offers many TutoringSessions (1 -> 0..*), each with specific subjects and expertise levels.
- Student makes a request for one TutoringSession (1 -> 0..*), specifying level and target date/time.
- TutoringSession may be cancelled by either Tutor or Student (0..* -> 0..*), with conditions on cancellation fees (75% fee if it cancels less than 24 hours prior, 25% discount for it if cancelling within 24 hours).
- Tutor receives many awards (1 -> 0..*), given monthly for best performance in each subject.
