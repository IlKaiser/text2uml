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
- PassengerAircraft 0..* is-a Aircraft 1
- Aircraft 1 performs 0..* Flight
- Passenger 0..* take part in 0..* Flight (via Ticket)
- Ticket 0..* per Flight 1
- Ticket 0..* for SeatCategory 1
- PassengerAircraft 1 has 0..* SeatCategory
- Aircraft 0..* part of Airline 0..1
- Airline 1 employs 0..* FlightAttendant
- Airline 1 employs 0..* Pilot
- Flight 1 worked by 0..* FlightAttendant
- Pilot 1 captain flies Aircraft 1
- Pilot 1..2 co-pilots on Flight 1
- Aircraft 0..* home Airport 0..1
- Flight 0..* departure Airport 1
- Flight 0..* destination Airport 1
