## Classes
- User
- Tutor: name, email, bankaccount; tutoringrole
- Student: name, email
- Subject: mathematics, science, literature
- TutoringOffer: tutoringlevel (primary/high/university), hourlyprice
- TutorAvailability: weekly (Thu starttime 10:00–endtime 11:30)
- TutoringRequest: tutoringlevel, sessiondate, starttime first session
- TutoringSession: sessiondate, starttime, endtime, sessionstatus, totalprice; confirm/alt slot; follow-up; cancel <24h student→75% price; tutor→25% discount next session
- TutoringElement
- Payment: paymentform (credit card/wire transfer), paymentdate
- BestTutorAward: monthly, year, per subject

## Relationships
- Tutor may be Student; both User
- Tutor offers TutoringOffer in Subject
- Student browses TutoringOffer
- Student makes TutoringRequest to Tutor
- Tutor confirms/offers TutoringSession
- Student & Tutor attend TutoringSession
- Student pays Payment for TutoringSession
- BestTutorAward to best Tutor per Subject
