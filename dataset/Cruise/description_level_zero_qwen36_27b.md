### Classes
Provider — name, location
Cruise — number, name, start date, end date
Employee — name, social security number
Guest — name, VIP status
Ship — name, number of decks, length, number of passengers
Travel Agency — name, address
Booking — unique booking number, booking date
Destination Area — name, sea name
Show — title, duration
Ticket — 

### Relationships
Provider (1) -> Cruise (0..*), (organizer, name, location), it sets the dates.
Cruise (1) -> Employee (0..*), (required staff, name, social security number), they support operations.
Guest (0..*) <-> Cruise (0..*), (participant, name, VIP status), taking part in the voyage.
Ship (1) -> Cruise (0..*), (vessel, name, decks, length, passenger count), it transports the group.
Travel Agency (1) -> Booking (0..*), (seller, name, address), it records the sale.
Booking (1) -> Cruise (1), (reservation, unique number, date), it secures the spot.
Cruise (1) -> Destination Area (1), (target, name, sea name), it marks the endpoint.
Cruise (1) -> Show (0..*), (entertainment, title, duration), it schedules the program.
Cruise (1) -> Ticket (0..*), (pass, issuance record), it grants entry.
Guest (0..*) -> Ticket (0..*), (holder, one per cruise), they present it.
