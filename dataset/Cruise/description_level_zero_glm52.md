## Classes

- **Cruise** — number, name, start date, end date
- **Provider** — name, location
- **Employee** — name, social security number
- **Guest** — name, VIP status
- **Ship** — name, number of decks, length, number of passengers
- **Booking** — unique booking number, booking date
- **TravelAgency** — name, address
- **DestinationArea** — name, sea name
- **Show** — title, duration
- **Ticket** — (no explicit attributes)

## Relationships

- A Cruise is organized by a specific Provider (1 -> 1).
- It requires many Employees (1 -> 0..*).
- Several Guests take part in it, each able to take several cruises (0..* -> 0..*).
- A Ship can be used for different cruises (1 -> 0..*).
- It is booked through a TravelAgency; each Booking links one Cruise to one agency (Cruise 1 -> 0..* Booking, TravelAgency 1 -> 0..* Booking).
- It always heads for a specific DestinationArea (1 -> 1).
- On it, guests are offered several Shows (1 -> 0..*).
- Several Tickets are issued for each Cruise, each belonging to exactly one cruise (1 -> 0..*).
- A Guest can have any number of them, only one per cruise (1 -> 0..*, constrained to one per Cruise).
