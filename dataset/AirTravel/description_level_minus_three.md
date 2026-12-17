## Classes
- Aircraft: name, type, year of manufacture, date of the next inspection
- passenger aircraft (Aircraft): number of seats; transport of passengers
- Flight: flight number, date
- Passenger: name, passport number
- Ticket: ticket number, price, upgrade desired
- seat category: designation, entertainment program, number of seats
- Airline: name
- flight attendant: name, date of employment, chief steward/stewardess
- Pilot: name, date of employment, license
- Airport: name, address, number of runways

## Relationships
- Aircraft performs several Flights
- Passenger takes part several Flights (M:N); Ticket per Flight
- Ticket for specific seat category
- passenger aircraft has several seat categories
- Aircraft part of Airline
- Airline employs flight attendants, Pilots
- flight attendants work on Flight
- Pilot flies aircraft as captain; 1–2 co-pilots
- Aircraft has home Airport
- Flight has departure Airport, destination Airport
