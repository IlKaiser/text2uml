## Classes
- Provider: name, location
- Cruise: number, name, start date, end date
- Employee: name, social security number
- Guest: name, VIP
- Ship: name, number of decks, length, number of passengers
- TravelAgency: name, address
- Booking: booking number, booking date
- DestinationArea: name, sea name
- Show: title, duration
- Ticket

## Relationships
- Provider 1 — organizes — Cruise many
- Cruise 1 — requires — Employee many
- Cruise many — Guest several
- Ship 1 — used for — Cruise many
- Cruise 1 — Booking many — TravelAgency 1
- Cruise many — heads for — DestinationArea 1
- Cruise 1 — offers — Show several
- Ticket 0..* — Cruise 1
- Guest 1 — Ticket 0..* (one per Cruise)
