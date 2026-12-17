## Classes
- OTS: students, tutors
- Tutor: name, email address, bank account; may be Student
- Student: name, email address
- Subject: mathematics, science, literature
- Offer: level of expertise (primary/high school/university), hourly price (subject-specific)
- Availability: weekly (Thursday 10:00–11:30)
- TutoringRequest: level, target date/time first session
- TutoringSession: price, agreed slot, follow-up session
- Payment: credit card, wire transfer
- TutorOfTheMonth award: monthly, per subject

## Relationships
- Tutor offers Offer in Subject
- Tutor specifies Availability
- Student browses Offers by Subject
- Student makes TutoringRequest to Tutor
- Tutor confirms or offers another slot for TutoringSession
- Student pays Payment after Session
- Session cancelled by Student (<24h → 75% price) or Tutor (<24h → 25% discount next session same Student)
- Award best Tutor per Subject monthly
