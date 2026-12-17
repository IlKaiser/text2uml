## Classes

- **De Lijn** — bus company; possesses busses, trajectories, lines; tests MENSO season ticket
- **Bus** — used for bus lines; assigned to trajectories; has line number
- **Trajectory** — requires approval by town authorities; may be refused (no appeal); may be changed; may be re-submitted; becomes operational at beginning of next calendar year; may be suspended; may be cancelled
- **Town Authority** — approves or refuses trajectories; may request trajectory changes
- **Line** — groups overlapping trajectories; has number; has destinations; has category
- **Category** — assigned to bus lines for MENSO project; determines trip price
- **MENSO Ticket** — season ticket; valid one year; price not known in advance; invoiced monthly
- **Trip** — price depends on line category; registered with time, date, line
- **User/Customer** — introduces card in ticket machine; invoiced monthly; may receive discount up to 20%; provides personal data on subscription
- **Ticket Machine** — next to bus door; registers time, date, line of trip
- **MENSO Card** — introduced in ticket machine; may be forgotten (user then pays by buying ticket or using another type of card)
- **Invoice** — monthly; discount up to 20% based on total amount; invoicing and payment in any order
- **Personal Data** — home address, office address, working hours

## Relationships

- De Lijn possesses Busses (1 -> 0..*), used for different bus lines with different destinations.
- It possesses Trajectories (1 -> 0..*), each requiring approval by Town Authority (0..* -> 1).
- Town Authority may refuse approval without appeal, or may ask it to change the trajectory; it may ask again for approval (procedure repeatable multiple times).
- Trajectory becomes operational at the beginning of the next calendar year (upon approval), and Buses can be assigned to it (0..* -> 0..*).
- It may be suspended for some time, and may be cancelled at a certain moment.
- Line groups overlapping Trajectories (1 -> 0..*), with partly the same and partly different routes (e.g. "Line 2 Campus" and "Line 2 Boskant" in Leuven, bifurcation with two different end points in alternative use, or shorter trajectory in late evening).
- It has a Category (0..* -> 1), assigned for MENSO project.
- Trip price depends on the Category of the Line (0..* -> 1).
- MENSO Ticket valid during one year (1 -> 0..* Trips), price not known in advance.
- User introduces MENSO Card in Ticket Machine (1 -> 1) upon entering the bus.
- It registers time, date, and line of the Trip (1 -> 0..*).
- User invoiced at end of each month for trips of the past month (1 -> 0..* Invoices).
- Invoice grants discount up to 20% based on total invoice amount (1 -> 1 User).
- Invoicing and payment happen in any order (customer may receive next invoice before first is paid).
- User provides Personal Data on subscription (1 -> 1): home address, office address, working hours.
- De Lijn combines it with MENSO card usage info to detect travel patterns, allowing optimisation of routes and frequency of bus lines.
