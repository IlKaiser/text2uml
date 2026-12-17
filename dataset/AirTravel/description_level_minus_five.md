## Classes
- Aircraft: name, type, year of manufacture, date of the next inspection
- Flight: flight number, date
- Passenger: name, passport number
- Ticket: ticket number, price, upgrade desired
- Passenger aircraft (Aircraft): number of seats
- Seat category: designation, entertainment program, number of seats
- Airline: name
- Flight attendant: name, date of employment, chief steward/stewardess
- Pilot: name, date of employment, license
- Airport: name, address, number of runways

## Relationships
- Aircraft 1 performs Flight several
- Flight many take-part Passenger many (Ticket per flight)
- Ticket many for Seat category 1
- Passenger aircraft 1 is-a Aircraft 1
- Passenger aircraft 1 has Seat category several
- Aircraft 0..* part-of Airline 0..1
- Airline 1 employs Flight attendant several
- Airline 1 employs Pilot several
- Flight attendant several work-on Flight 1
- Pilot 1 captain-flies Flight 1; Pilot 1..2 co-pilots Flight 1
- Aircraft 0..* home Airport 0..1
- Flight * departure Airport 1
- Flight * destination Airport 1
