Classes
Provider — name, location
Cruise — number, name, start date, end date
Employee — name, social security number
Guest — name, VIP status
Ship — name, number of decks, length, number of passengers
Booking — booking number, booking date
Travel Agency — name, address
Destination Area — name, sea name
Show — title, duration
Ticket

Relationships
Cruise 1 -> 1 Provider (organized by it)
Cruise 1 -> 0..* Employee (requiring them)
Guest 0..* -> 1 Cruise (taking part in one)
Ship 1 -> 0..* Cruise (being used for them)
Cruise 1 -> 1 Travel Agency (booked through its agency)
Cruise 1 -> 1 Destination Area (heading for a specific area)
Cruise 1 -> 0..* Show (offering them)
Ticket 1 -> 1 Cruise (belonging to it)
Guest 1 -> 0..* Ticket (having them, only one per cruise)
