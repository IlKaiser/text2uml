## Classes
- Organizer: firstName, lastName, email(username), postalAddress, phonenumber, password
- Attendee: firstName, lastName, email(username), password, attendancestatus(attend/maybe/cannot)
- Person (Organizer/Attendee)
- Event: startDateTime, endDateTime, occasion, invitationStatus
- EventType: name, description
- Invitation: firstName, lastName, email
- Location: name, address
- Checklist
- Task: taskstatus(needsdone/done/notapplicable), forAttendee

## Relationships
- Organizer organizes Event (one small, several large)
- Event isOfType EventType; Organizer selects/creates EventType
- Event heldAt Location; Organizer selects/creates Location
- Organizer sends Invitation to Attendee
- Attendee accepts Invitation, creates account
- Organizer mayBe Attendee
- Attendee repliesTo Event
- Organizer views invitationStatus of Event
- Event has Checklist; EventType has Checklist
- Checklist contains Task
- Organizer adds Task to Checklist (next Event of EventType)
- Organizer sets Task taskstatus
- Organizer designates Task forAttendee
- Attendee selects Task (bringing to Event)
