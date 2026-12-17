## Classes
- Person: firstName, lastName, email(=username), password
- Organizer(Person): postalAddress, phoneNumber
- Attendee(Person): attendanceStatus{will/maybe/cannot attend}
- Event: startDateTime, endDateTime, occasion, invitationStatus
- KindOfEvent: name (birthday party, graduation party…)
- Location: name, address
- Checklist
- Task: TaskStatus{needsToBeDone/done/notApplicable}, byAttendee(flag)
- Invitation

## Relationships
- Event—Organizer: 1 event, 1..* organizers
- Organizer—Attendee: 0..1 organizer also attends, 0..1
- Event—Invitation: 1 event, 0..* invitations
- Attendee—Invitation: 1 attendee, 1 invitation
- Event—Attendee: 1 event, 0..* attendees
- Event—KindOfEvent: 0..* events, 1 kind
- Event—Location: 0..* events, 1 location
- Event—Checklist: 1 event, 1 checklist
- Checklist—Task: 1 checklist, 0..* tasks
- KindOfEvent—Checklist: 1 kind, 1 checklist
- KindOfEvent—Task: 1 kind, 0..* tasks
- Task—Attendee: 0..1 attendee, 0..* tasks
