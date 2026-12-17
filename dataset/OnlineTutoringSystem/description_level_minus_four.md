## Classes
- OTS
- Tutor: name, email address, bank account; may be Student
- Student: name, email address
- Subject: mathematics, science, literature
- TutoringOffer: level of expertise (primary/high school/university), hourly price (subject-specific)
- weekly availability: e.g. Thursdays 10:00–11:30
- TutoringRequest: level of tutoring, target date and time of first session
- TutoringSession: agreed time; Student cancel <24h pays 75% price; Tutor cancel <24h gives 25% discount next session
- Payment
- creditcard
- wiretransfer
- Award: tutor-of-the-month, monthly

## Relationships
- OTS used by Student, Tutor
- Tutor offers TutoringOffer
- TutoringOffer in Subject
- Tutor specifies weekly availability
- Student browses TutoringOffer
- Student makes TutoringRequest to Tutor
- TutoringRequest in Subject
- TutoringRequest for TutoringSession
- Tutor confirms/reschedules TutoringSession
- Student, Tutor attend TutoringSession
- TutoringSession schedules follow-up TutoringSession
- Student Payment for TutoringSession
- Payment by creditcard, wiretransfer
- TutoringSession cancelled by Student or Tutor
- Award for best Tutor per Subject
