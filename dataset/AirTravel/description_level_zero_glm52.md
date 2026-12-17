## Classes

- **Aircraft** — name, type, year of manufacture, date of next inspection
- **PassengerAircraft** (specialization of Aircraft, exclusively for passenger transport) — number of seats
- **Flight** — flight number, date
- **Passenger** — name, passport number
- **Ticket** (personalized) — ticket number, price, upgrade desired
- **SeatCategory** — designation, entertainment program (boolean), number of seats
- **Airline** — name
- **FlightAttendant** — name, date of employment, chief steward or stewardess (boolean)
- **Pilot** — name, date of employment, license
- **Airport** — name, address, number of runways

## Relationships

- Aircraft performs Flight (1 -> 0..*), several per aircraft.
- Passenger takes part in Flight (0..* -> 0..*), several passengers per flight, several flights per passenger.
- Ticket belongs to Passenger and Flight (0..* -> 1, 0..* -> 1), (personalized) per passenger per flight.
- It is for a specific SeatCategory (0..* -> 1).
- PassengerAircraft inherits from Aircraft, exclusively for passenger transport.
- It has SeatCategory (1 -> 0..*), several categories per aircraft.
- Aircraft is part of Airline (0..* -> 0..1), each can belong to one airline.
- It employs FlightAttendant (1 -> 0..*), several per airline.
- It employs Pilot (1 -> 0..*), several per airline.
- FlightAttendant works on Flight (0..* -> 0..*), several per flight.
- Pilot flies it as captain (0..* -> 1), exactly one per flight.
- They fly as co-pilots (0..* -> 1..2), one or two per flight.
- Aircraft has home Airport (0..* -> 0..1), each can have one.
- Flight has departure Airport (0..* -> 1), exactly one per flight.
- It has destination Airport (0..* -> 1), exactly one per flight.
