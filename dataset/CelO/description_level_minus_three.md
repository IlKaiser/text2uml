## Classes
- CelO application: organizes birthday celebrations, events; used by family, group of friends
- Organizer: first name, last name, email address/username, postal address, phone number, password
- Attendee: first name, last name, email address/username, password; attendance (will/maybe/cannot attend), reply, brings
- Account: new password, email address username
- Event: start date/time, end date/time, occasion; invitation status
- Kind of event (birthday party, graduation party)
- Location: name, address
- Checklist
- Task: task status (needs to be done/has been done/not applicable); assigned to attendee (birthday cake, birthday candles)
- Invitation (email invitation)

## Relationships
- Event has 1 organizer (small) / several (large); organizer attends or only manages
- Organizer invites Attendees via Invitation; Attendee reply
- Event at Location; Event of kind of event
- Event has event-specific Checklist of Tasks
- Organizer adds new Task, reusable next event
- Organizer designates Task for Attendee; confirmed attendees select tasks; organizer sees who is bringing what
