## Classes
- **Person**: firstName, lastName, email(=username), postalAddress, phoneNumber, password
- **Organizer**(Person): manages, may attend
- **Attendee**(Person): account, invitationStatus{attend/maybe/cannot}
- **Event**: startDateTime, endDateTime, occasion
- **KindOfEvent**: example birthday party, graduation party (select/new)
- **Location**: name, address (select/new)
- **Checklist**: event-specific
- **Task**: status{needsToBeDone,done,notApplicable}, forAttendee; reusable nextEvent; example birthday cake, birthday candles

## Relationships
- Event has 1..* Organizer
- Organizer invites 0..* Attendee
- Event of KindOfEvent
- Event at Location
- Event has Checklist
- Checklist contains 0..* Task
- Organizer adds/completes Task
- Organizer designates Task forAttendee
- Attendee selects/brings Task (shown to confirmed Attendees)
- Organizer views invitationStatus
