## Classes

- CelOApplication — families and groups of friends; birthday celebrations and other events; task-completion tracking; attendance tracking; attendee contribution indication.
- Organizer — first name, last name, email address (username), postal address, phone number, password; event planning; attendee invitations; invitation-status view; checklist status updates; task addition; attendee task designation; management-only or attendance role.
- Attendee — first name, last name, email address from invitation; optional account creation; attendance response (will attend, maybe will attend, cannot attend); task selection; event contribution indication.
- Account — username (email address), password.
- Event — kind, required start date/time, required end date/time, occasion, location.
- EventKind — list entry or organizer-created kind (birthday party, graduation party).
- Location — list entry or organizer-created place (name, address).
- Invitation — email invitation; invitee first name, last name, email address; reply status (replied, not yet replied); attendance status (will attend, maybe will attend, cannot attend).
- Checklist — event-specific task list for a selected event.
- Task — description (bring birthday cake, bring birthday candles); reusable list item.
- ChecklistTask — event-specific task entry; status (needs to be done, has been done, not applicable); attendee-accomplishable designation.

## Relationships

- Event — Organizer, 1 -> 1 (small event, typical) / 1 -> 2..* (larger event), management role; it may have an organizer with no attendance role or an organizer with attendance too.
- Organizer — Account, 1 -> 1, email address as username, password.
- Attendee — Account, 1 -> 0..1, creation option for no prior account, invitation email as username, new password.
- Event — EventKind, 1 -> 1, organizer choice from list or new kind creation.
- Event — Location, 1 -> 1, list choice or new location creation (name, address).
- Organizer — Invitation, 1 -> 0..*, attendee invitation via first name, last name, email address.
- Event — Invitation, 1 -> 0..*, invitation-status view for organizer (replied count, not-yet-replied count, definite attendees, possible attendees).
- Invitation — Attendee, 1 -> 1, email receipt, attendance response option (will attend, maybe will attend, cannot attend).
- Event — Checklist, 1 -> 1, event-specific checklist presentation on organizer selection.
- EventKind — Task, 1 -> 0..*, reusable task list (birthday cake example; organizer-added task available for next event, birthday candles for next birthday party too).
- Checklist — ChecklistTask, 1 -> 0..*, event-specific task entries.
- ChecklistTask — Task, 1 -> 1, reusable task definition per entry.
- Organizer — ChecklistTask, 1 -> 0..*, status control (needs to be done, has been done, not applicable) and attendee-accomplishable designation.
- ChecklistTask — Attendee, 0..* -> 0..*, attendee-designated tasks visible to confirmed-attendance attendees; they select tasks; organizer sees attendee-task contribution map.
