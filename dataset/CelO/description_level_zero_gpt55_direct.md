## Classes

- CelOApplication — support for families and friend groups; its scope: birthday celebrations and other events; its tracking: task completion, attendance, attendee bring-items.
- Organizer — firstName, lastName, emailAddress (username), postalAddress, phoneNumber, password; they indicate event kind, invite attendees, view invitation status, update checklist task status, add tasks, designate attendee tasks; their event role: management-only or management plus attendance.
- Attendee — firstName, lastName, emailAddress (username from invitation), password (new, account creation only); they receive email invitation, create optional account, reply will attend / maybe / cannot attend, indicate bring-items, select attendee tasks.
- Account — username (email address), password; its roles: organizer credentials, attendee optional account.
- EventKind — name; its source: list entry or organizer-created new kind; its examples: birthday party, graduation party.
- Location — name, address; its source: list entry or organizer-created new location.
- Invitation — email invitation; its invitee data: firstName, lastName, emailAddress; its reply state: replied / not yet replied; its attendance state: will attend / maybe / cannot attend, coming for sure / maybe.
- Checklist — event-specific task list; its organizer view: presentation after event selection; its attendee view: attendee-designated tasks for confirmed attendance.
- Task — description; its examples: bring birthday cake, bring birthday candles; its per-event status: needs to be done / done / not applicable; its roles: reusable list item, attendee-accomplishable item, attendee selection.
- Event — startDateTime (required), endDateTime (required), occasion (required), kind, location (required); its contents: organizers, invitations, invitation status, checklist.

## Relationships

- CelOApplication to Event, 1 -> 0..*, its supported events (families and friend groups; birthday celebrations and other events).
- Event to Organizer, 1 -> 1..*, it has their management (small event typical: 1; larger event: several; their attendance optional; their event selection action: checklist presentation).
- Organizer to Account, 1 -> 1, they have its login credentials (email address as username; password) and profile data (first/last name, postal address, phone number).
- Attendee to Account, 1 -> 0..1, they have its account creation option (email invitation receipt; no existing account precondition; username: invitation email; password: new password).
- Event to EventKind, 1 -> 1, it has its kind (list selection or new kind creation; examples: birthday party, graduation party).
- Event to Location, 1 -> 1, it has its location (list selection or new location creation; new location data: name and address).
- Organizer to Invitation, 1 -> 0..*, they create and view its status per event (invitee first/last/email; reply counts: replied/not yet; attendance sets: coming for sure/maybe).
- Event to Invitation, 1 -> 0..*, it has its attendee invitations and invitation status.
- Invitation to Attendee, 1 -> 1, it has their email receipt and response (will attend / maybe / cannot attend).
- Organizer to Attendee, 1 -> 0..1, they have same-event role overlap (manager-only alternative; manager+attendee alternative).
- Event to Checklist, 1 -> 1, it has its organizer selection result (event-specific checklist; examples by kind).
- EventKind to Task, 1 -> 0..*, it has its checklist catalog by kind (birthday party example: birthday cake; added birthday candles task reusable for next birthday party).
- Checklist to Task, 1 -> 0..*, it has their per-task event status (needs to be done / done / not applicable).
- Organizer to Task, 1 -> 0..*, they have its checklist control (status update; new task addition; attendee-accomplishable designation).
- Task to Attendee, 0..* -> 0..*, it has their visible list and selection (attendee-designated tasks only; confirmed attendance only; organizer view: attendee-to-task, item-to-bring).
