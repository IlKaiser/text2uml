## Classes
- Provider — name, location.
- Cruise — number, name, start date, end date.
- Employee — name, social security number.
- Guest — name, VIP status.
- Ship — name, deck count, length, passenger count.
- Booking — unique booking number, booking date.
- TravelAgency — name, address.
- DestinationArea — name, sea name.
- Show — title, duration.
- Ticket — no stated attributes.

## Relationships
- Cruise -> Provider, 1 -> 1, it is organized by a specific one.
- Cruise -> Employee, 1 -> 1..*, it requires many.
- Cruise -> Guest, 1 -> 1..*; Guest -> Cruise, 1 -> 0..*, it has several, they can take several of them.
- Ship -> Cruise, 1 -> 0..*, it can be used for different ones.
- Booking -> Cruise, 1 -> 1, it books one.
- Booking -> TravelAgency, 1 -> 1, it is through one.
- Cruise -> DestinationArea, 1 -> 1, it always heads for a specific one.
- Cruise -> Show, 1 -> 1..*, its guests are offered several.
- Cruise -> Ticket, 1 -> 1..*; Ticket -> Cruise, 1 -> 1, it has several, each one belongs to exactly one.
- Guest -> Ticket, 1 -> 0..*, it can have any number (max 1 per Cruise).
