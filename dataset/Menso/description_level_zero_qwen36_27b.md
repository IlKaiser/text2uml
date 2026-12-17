### Classes
`BusCompany` — possesses trajectories, assigns buses, tests MENSO, optimizes routes/frequency
`Bus` — carries line number, assigned to trajectory, hosts ticket machine
`Line` — groups overlapping trajectories, assigned category, identified by number
`Trajectory` — requires town approval, becomes operational next year, subject to suspension/cancellation
`TownAuthority` — approves/refuses trajectories, requests changes
`MENSO` — valid one year, price depends on line category, invoiced monthly
`Category` — assigned to lines, determines trip pricing
`Trip` — records time/date/line, paid via MENSO or standard ticket/card
`TicketMachine` — located at bus door, registers trip details upon card insertion
`Customer` — subscribes to MENSO, provides personal data, receives invoices, eligible for discount
`PersonalData` — contains home address, office address, working hours
`Invoice` — generated monthly from trips, amount dictates discount, issued independently of payment order
`Payment` — processed in any order relative to invoicing
`Discount` — up to 20%, granted based on total invoice amount

### Relationships
`BusCompany` (1 -> 0..*) `Trajectory`, with routes requiring town approval, operational next calendar year, subject to suspension or cancellation.
`TownAuthority` (1 -> 0..*) `it`, with approval or refusal without appeal, change requests for repeated re-submission.
`BusCompany` (1 -> 0..*) `Bus`, with assignment to approved trajectories.
`Line` (1 -> 0..*) `it`, with grouping of overlapping routes sharing numbers, accommodation of evening shortenings or endpoint bifurcations.
`Line` (1 -> 1) `Category`, with pricing tier assignment for the MENSO project.
`MENSO` (1 -> 0..*) `Customer`, with one-year validity, monthly invoicing based on trip categories.
`Customer` (1 -> 1) `PersonalData`, with provision of home address, office address, and working hours upon subscription.
`Trip` (0..* -> 1) `it`, with time, date, and route recording, category-dependent pricing.
`TicketMachine` (1 -> 0..*) `it`, with detail registration upon card insertion at the bus door.
`Customer` (1 -> 0..*) `it`, with payment via MENSO card or standard ticket/card.
`Invoice` (1 -> 0..*) `it`, with monthly statement generation from collected route data.
`Invoice` (1 -> 0..1) `Discount`, with up to 20% grant based on total amount.
`Customer` (1 -> 0..*) `it`, with statement receipt in any order relative to payment.
`Customer` (1 -> 0..*) `Payment`, with transaction processing independent of invoice arrival.
`BusCompany` (1 -> 0..*) `Customer`, with combination of personal and trip data for travelling pattern detection, optimizing route frequency.
