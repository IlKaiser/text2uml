Classes
Aircraft — name, type, year of manufacture, next inspection date
Flight — flight number, date
Passenger — name, passport numbers
Ticket — ticket number, price, upgrade desired
Passenger Aircraft — seats (number), special for passenger transport
Seat Category — designation, offers entertainment program, seats (count)
Airline — name
Flight Attendant — name, date of employment, chief steward/stewardess status
Pilot — name, date of employment, license
Airport — name, address, runways (number)

Relationships
Aircraft 0..* -> 1 Flight (performs)
Passenger 0..* -> 1..* Flight (taking part in its flights)
Flight 1 -> 0..* Ticket
PA 1 -> 1..* Seat Category
Ticket 0..* -> 1 SC
Aircraft 0..* -> 1 its Airline
Airline 1 -> 0..* Flight Attendant
Airline 1 -> 0..* Pilot
Flight 1 -> 1..* Flight Attendant
Flight 1 -> 1..3 Pilot
Aircraft 0..* -> 1 its home Airport
Flight 1 -> 1 Departure Airport, 1 Destination Airport
