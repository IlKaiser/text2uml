## Classes

- **CelO Application** — helps families and groups organize birthday celebrations and other events
- **Organizer** — first name, last name, email (username), postal address, phone number, password; manages events, optionally attends
- **Event** — start date/time, end date/time, occasion; small ones typically one organizer, larger ones several
- **EventKind** — type of event (birthday party, graduation party); selectable from list or newly created
- **Location** — name, address; selectable from list or newly created
- **Attendee** — first name, last name, email address; account (password, email as username); attendance status (will attend, maybe attend, cannot attend)
- **Invitation** — email invitation sent to attendees by organizer
- **Checklist** — event-specific, for a selected event
- **Task** — status (needs to be done, has been done, not applicable); can be designated for attendees; new ones available for next event of same kind

## Relationships

- Organizer manages Event (1 -> 0..*), small ones typically one organizer, larger ones several.
- Organizer optionally attends Event (0..1 -> 0..*), sometimes only managing, sometimes also attending.
- Organizer indicates EventKind for Event (1 -> 1), by selecting from list or creating new kind.
- Event has Location (1 -> 1), from list or newly created (name, address).
- Organizer invites Attendee to Event (1 -> 0..*), by entering first/last names and email addresses.
- Attendee receives Invitation (0..* -> 1), via email.
- Attendee creates account (0..1 -> 1), with new password and email from it as username (only for those without existing account).
- Attendee indicates attendance status for Event (0..* -> 1), options: will attend, maybe attend, cannot attend.
- Organizer views invitation status of Event (1 -> 0..*), sees replies, non-replies, confirmed and maybe attendees.
- Event has Checklist (1 -> 1), event-specific, presented to organizer for a selected event.
- Checklist contains Task (1 -> 0..*), each with status set by organizer (needs to be done, has been done, not applicable).
- Organizer adds new Task to Checklist (1 -> 0..*), they also available for next event of same EventKind.
- Organizer designates Task for attendees to accomplish (1 -> 0..*), e.g., birthday cake brought by an attendee.
- Confirmed Attendee views designated Task (0..* -> 0..*), list shown only to them.
- Attendee selects Task (0..* -> 0..*), organizer sees who is bringing what to the event.
