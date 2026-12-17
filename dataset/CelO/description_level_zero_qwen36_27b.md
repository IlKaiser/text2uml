### Classes
Organizer — first name, last name, email address (username), postal address, phone number, password, attendance flag.
Event — kind (selected or created), start date/time, end date/time, occasion, invitation status.
Location — name, address.
Attendee — first name, last name, email address, password (username), attendance status (will/maybe/cannot).
Task — description, status (needs to be done/done/not applicable), attendee designation flag.

### Relationships
Organizers (1..* -> 1) manage Events, with kind, start/end dates, occasion, and location included, tracking invitation replies and task completion for it.
Events (1 -> 1) link to Locations, with selection from a list or creation via name and address for it.
Events (1 -> 0..*) invite Attendees, with email invitations sent and attendance status reported for them.
Events (1 -> 0..*) contain Tasks, with an event-specific checklist provided for status tracking on it.
Organizers (1..* -> 0..*) add Tasks to lists, with availability extended to future events of the same kind for them.
Tasks (0..* -> 0..*) designate Attendees for accomplishment, with visibility restricted to those with confirmed attendance for them.
Attendees (0..* -> 0..*) select Tasks, with item assignments visible to organizers on them.
Organizers (1..* -> 0..*) may also attend Events, with dual manager and guest roles applied to it.
