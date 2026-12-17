## Classes

- OTS — online tutoring system, used by students and tutors.
- Student — registered user, name, email address.
- Tutor — registered user, name, email address, bank account, possible student role.
- Subject — tutoring area, examples: mathematics, science, literature.
- TutoringOffer — online offer, subject, expertise level, hourly session price, subject-specific price possible.
- WeeklyAvailability — tutor availability slot, day, start time, end time, example: Thursday 10:00–11:30.
- TutoringRequest — requested tutoring level, target date and time for first session.
- TutoringSession — agreed date and time, first or follow-up session, actual tutoring event, cancellable.
- Payment — session payment, method: credit card or wire transfer.
- Cancellation — session cancellation, actor: student or tutor, timing relative to session.
- Discount — 25% discount, next session with same student.
- TutorOfTheMonthAward — monthly award, best tutors per subject.

## Relationships

- OTS and Student, 1 -> 0..*, it is used by registered students.
- OTS and Tutor, 1 -> 0..*, it is used by tutors.
- Tutor and Student, 0..1 -> 0..1, tutor may also have student role.
- Tutor and TutoringOffer, 1 -> 0..*, offers online tutoring after registration.
- TutoringOffer and Subject, 0..* -> 1, offer in a specific subject.
- Tutor and WeeklyAvailability, 1 -> 0..*, weekly tutoring availability slots.
- Student and TutoringOffer, 1 -> 0..*, browse available offers in a specific subject.
- Student and TutoringRequest, 1 -> 0..*, makes request from designated tutor.
- TutoringRequest and Tutor, 0..* -> 1, request to designated tutor.
- TutoringRequest and Subject, 0..* -> 1, requested subject through the selected offer.
- TutoringRequest and TutoringSession, 1 -> 0..1, first session proposed with target date and time.
- Tutor and TutoringRequest, 1 -> 0..*, confirms requested session or offers another slot.
- Student and TutoringSession, 1 -> 0..*, expected attendance at agreed time.
- Tutor and TutoringSession, 1 -> 0..*, expected attendance at agreed time.
- TutoringSession and TutoringSession, 0..1 -> 0..*, follow-up sessions may be scheduled by student-tutor agreement during a session.
- Student and Payment, 1 -> 0..*, pays after actual session.
- Payment and TutoringSession, 1 -> 1, payment for the session.
- Student and Cancellation, 1 -> 0..*, may cancel session.
- Tutor and Cancellation, 1 -> 0..*, may cancel session.
- Cancellation and TutoringSession, 1 -> 1, cancellation of a tutoring session.
- Student and Payment, 1 -> 0..*, student cancellation <24 hours before session, 75% of session price due.
- Tutor and Discount, 1 -> 0..*, tutor cancellation within 24 hours, 25% discount required.
- Discount and Student, 0..* -> 1, discount for tutor’s next session with same student.
- TutorOfTheMonthAward and Tutor, 0..* -> 1..*, awarded at end of each month to best tutors.
- TutorOfTheMonthAward and Subject, 0..* -> 1, award per subject.
