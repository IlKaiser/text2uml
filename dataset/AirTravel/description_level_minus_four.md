## Classes
- Aircraft: name, type, year of manufacture, date of the next inspection
- PassengerAircraft (Aircraft): number of seats
- Flight: flight number, date
- Passenger: name, passport number
- Ticket: ticket number, price, upgrade desired
- SeatCategory: designation, entertainment program, number of seats
- Airline: name
- FlightAttendant: name, date of employment, chief steward/stewardess
- Pilot: name, date of employment, license
- Airport: name, address, number of runways

## Relationships
- Aircraft performs several Flight
- Passenger takes part in Flight (many-many)
- Ticket per Flight per Passenger
- Ticket for SeatCategory
- PassengerAircraft has several SeatCategory
- Aircraft part of Airline
- Airline employs FlightAttendant, Pilot
- FlightAttendant works on Flight
- Pilot captain flies Flight aircraft plus one/two Pilot co-pilots
- Aircraft has home Airport
- Flight departure Airport, destination Airport
