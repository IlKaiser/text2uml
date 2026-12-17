### Classes
Aircraft — name, type, year of manufacture, date of next inspection
Flight — flight number, date
Passenger — name, passport number
Ticket — ticket number, price, upgrade desired
PassengerAircraft — number of seats
SeatCategory — designation, entertainment program availability, seat count
Airline — name
FlightAttendant — name, date of employment, chief steward or stewardess status
Pilot — name, date of employment, license
Airport — name, address, number of runways

### Relationships
Aircraft (1 -> 0..*) Flight, flight number and date stored for each journey.
Flight (0..* -> 0..*) Passenger, names and passport numbers recorded for participants.
Flight (1 -> 1) Ticket, ticket number, price, and upgrade preference captured.
PassengerAircraft (1 -> 0..*) SeatCategory, designation, entertainment program availability, and seat count listed per category.
Ticket (1 -> 1) SeatCategory, specific category assignment required.
Aircraft (0..1 -> 1) Airline, operating company linkage maintained for it.
Airline (1 -> 0..*) FlightAttendant, name, employment date, and chief steward or stewardess status tracked for them.
Airline (1 -> 0..*) Pilot, name, employment date, and license details maintained for them.
Flight (1 -> 0..*) FlightAttendant, multiple crew members assigned to it.
Flight (1 -> 1..3) Pilot, one captain and one or two co-pilots designated for it.
Aircraft (0..1 -> 1) Airport, home base marked for it with name, address, and runway count.
Flight (1 -> 1) Airport, departure and destination locations specified for it.
PassengerAircraft (specialization) Aircraft, exclusive passenger transport usage enforced for it.
