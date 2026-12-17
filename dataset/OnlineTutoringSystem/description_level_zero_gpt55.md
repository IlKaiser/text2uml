## Classes

- OTS — online tutoring system, Student and Tutor user roles.
- Student — registered user (name, email address), offer browsing, request creation, session attendance, payment, cancellation; may also be Tutor.
- Tutor — registered user (name, email address, bank account), online offer creation, weekly availability, request response, session attendance, cancellation; may also hold Student role.
- Subject — tutoring topic (mathematics, science, literature, etc.).
- TutoringOffer — online tutoring offer, expertise level (primary school, high school, university, etc.), hourly price (subject-specific).
- WeeklyAvailabilitySlot — tutor availability (weekly day/time range, e.g. Thursday 10:00–11:30).
- TutoringRequest — designated tutor request, requested tutoring level, suggested target date/time for first session.
- TutoringSession — agreed tutoring slot, actual session, possible follow-up session.
- Payment — post-session payment, method (credit card or wire transfer), session price basis.
- Cancellation — session cancellation, actor (student or tutor), timing relative to session.
- Discount — 25% discount obligation, next session to same student.
- TutorOfTheMonthAward — end-of-month award, best tutors per subject.

## Relationships

- OTS–Student — 1 -> 0..*, user role (registered student, name and email address).
- OTS–Tutor — 1 -> 0..*, user role (registered tutor, name, email address, bank account).
- Tutor–Student — 1 -> 0..1, optional dual role (a tutor may also be it).
- Tutor–TutoringOffer — 1 -> 0..*, post-registration online offers (different subjects, expertise level, subject-specific hourly price).
- TutoringOffer–Subject — 0..* -> 1, topic scope (mathematics/science/literature/etc., expertise and hourly price specific to it).
- Tutor–WeeklyAvailabilitySlot — 1 -> 0..*, weekly availability specification (tutoring sessions, day/time range).
- Student–TutoringOffer — 1 -> 0..*, browse action (available offers, specific subject).
- Student–TutoringRequest — 1 -> 0..*, request action (designated tutor, requested level).
- TutoringRequest–Tutor — 0..* -> 1, designated tutor target (response options: confirm requested session, offer another slot).
- TutoringRequest–TutoringSession — 1 -> 0..1, first-session proposal/agreement (suggested target date/time, confirmed slot or alternate slot).
- Student–TutoringSession — 1 -> 0..*, agreed session participation (expected attendance at agreed time).
- Tutor–TutoringSession — 1 -> 0..*, agreed session participation (expected attendance at agreed time).
- TutoringSession–TutoringSession — 1 -> 0..1, follow-up scheduling option (agreement by its student and tutor during it).
- Student–Payment — 1 -> 0..*, post-actual-session payment action (credit card or wire transfer).
- Payment–TutoringSession — 1 -> 1, paid session (session price basis).
- TutoringSession–Cancellation — 1 -> 0..1, cancellation option (actor: student or tutor).
- Student–Cancellation — 1 -> 0..*, actor option (exclusive with tutor actor, <24h prior: 75% of its price due).
- Tutor–Cancellation — 1 -> 0..*, actor option (exclusive with student actor, within 24h: 25% discount offer for its next session with same student).
- Cancellation–Payment — 1 -> 0..1, student late-cancellation charge (75% of session price).
- Cancellation–Discount — 1 -> 0..1, tutor late-cancellation consequence (25% discount obligation).
- Discount–TutoringSession — 1 -> 1, application target (next session, same student).
- Subject–TutorOfTheMonthAward — 1 -> 1..*, end-of-each-month award scope (best tutors in it).
- Tutor–TutorOfTheMonthAward — 0..* -> 0..*, recipient role (best tutors).
