## Classes

- **OTS** — system used by students and tutors.
- **Student** — name, email address.
- **Tutor** — name, email address, bank account, level of expertise, hourly price, weekly availability; may also be a Student.
- **Subject** — name (e.g. mathematics, science, literature).
- **TutoringOffer** — level of expertise, hourly price (subject-specific).
- **TutoringRequest** — level of tutoring, target date and time.
- **TutoringSession** — date, time, status (agreed, cancelled, completed).
- **Payment** — method (credit card or wire transfer).
- **TutorOfTheMonthAward** — month, subject.

## Relationships

- OTS used by Student (1 -> 0..*) and Tutor (1 -> 0..*).
- Tutor may also be a Student (1 -> 0..1, role overlap).
- Tutor offers TutoringOffer (1 -> 0..*), it associated with one Subject (0..* -> 1), specifying level of expertise and hourly price (subject-specific).
- Tutor specifies weekly availability (1 -> 0..*), e.g. Thursdays 10:00–11:30.
- Student browses TutoringOffer (1 -> 0..*) in a specific Subject, then makes TutoringRequest to a designated Tutor (1 -> 0..*), it specifying level of tutoring and target date/time of first session.
- Tutor confirms requested TutoringSession or offers an alternative slot (1 -> 0..1).
- Student attends TutoringSession (0..* -> 1), Tutor attends it (0..* -> 1), both expected at the agreed time.
- TutoringSession may have a follow-up TutoringSession (0..* -> 0..1), it agreed upon by Student and Tutor during the session.
- Student pays Payment for TutoringSession (1 -> 1), via credit card or wire transfer.
- TutoringSession may be cancelled by either Student or Tutor (0..* -> 1, either party).
- Student cancels less than 24 hours prior -> 75% of its price paid (constraint on Payment).
- Tutor cancels within 24 hours -> 25% discount on next TutoringSession to the same Student (constraint on it).
- TutorOfTheMonthAward given monthly per Subject (1 -> 0..*), for the best Tutors in each subject.
