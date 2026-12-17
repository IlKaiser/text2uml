**Classes**
Student — name, email address
Tutor — name, email address, bank account
TutoringOffer — subject, expertise level, hourly price, weekly availability
TutoringRequest — designated tutor, tutoring level, target date, target time
TutoringSession — agreed date, agreed time, follow-up scheduling, cancellation rules, payment method
Payment — amount, method (credit card, wire transfer)
TutorOfTheMonthAward — subject, monthly period

**Relationships**
Tutor, Student (1 -> 1), overlapping roles, sharing registration data.
Tutor, TutoringOffer (1 -> 0..*), (subject, expertise level, hourly price, weekly availability) attached to it.
Student, TutoringRequest (1..* -> 0..*), (designated Tutor, tutoring level, target date, target time) linked to it.
TutoringRequest, TutoringSession (1 -> 0..1), (confirmed by the designated Tutor, or rescheduled to another slot) resulting in it.
TutoringSession, Student (1 -> 1), (agreed time attendance required, Payment (credit card, wire transfer) triggered after completion) involving it.
TutoringSession, Tutor (1 -> 1), (agreed time attendance required, follow-up scheduling enabled during the meeting) involving it.
Student, TutoringSession (1 -> 0..*), (cancellation less than 24 hours prior, 75% price penalty incurred) affecting it.
Tutor, TutoringSession (1 -> 0..*), (cancellation within 24 hours, 25% discount offered for the next session to the same Student) affecting it.
Tutor, TutorOfTheMonthAward (1 -> 0..1), (monthly selection per subject, best performance recognized) granted to it.
