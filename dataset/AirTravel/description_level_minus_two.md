## Classes
- Aircraft: name, type, year of manufacture, date of next inspection
- PassengerAircraft(Aircraft): number of seats
- Flight: flight number, date
- Passenger: name, passport number
- Ticket: ticket number, price, upgrade desired
- SeatCategory: designation, entertainment program, number of seats
- Airline: name
- FlightAttendant: name, date of employment, chief steward/stewardess
- Pilot: name, date of employment, license
- Airport: name, address, number of runways

## Relationships
- Aircraft performs several Flights
- Flight has several Passengers; Passenger takes several Flights; Ticket per Flight, for one SeatCategory
- PassengerAircraft has several SeatCategories
- Aircraft part of Airline
- Airline employs FlightAttendants, Pilots
- FlightAttendants work on Flight
- Pilot captain flies aircraft; 1–2 co-pilots
- Aircraft has home Airport
- Flight has departure Airport, destination Airport
