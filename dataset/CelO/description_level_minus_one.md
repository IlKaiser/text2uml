## Classes
- **person**: firstName, lastName, emailAddress(=username), postalAddress, phoneNumber, password
- **personRole**: Organizer, Attendee
- **Organizer**: manages, may attend event
- **Attendee**: registration status {will/maybe/cannot attend}; brings tasks
- **registration**
- **Event**: startTime, endTime, occasion; invitationStatus
- **eventType**: birthday party, graduation party; from list or new
- **Location**: name, address; from list or new
- **Checklist**
- **task**: description; taskStatus {needsDone, done, notApplicable}
- **checklistTask**: assignable to attendee; reusable next event (birthday cake, candles)

## Relationships
- Event has 1+ Organizer
- Event of eventType
- Event at Location
- Organizer invites Attendee to Event
- Attendee registration to Event
- Event has Checklist of checklistTask
- Organizer creates/updates task, designates task for Attendee
- Attendee selects/accomplishes checklistTask
