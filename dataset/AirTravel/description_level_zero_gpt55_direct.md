## Classes

- Aircraft (A) — name, type, year of manufacture, next inspection date.
- Flight (F) — flight number, date.
- Passenger (P) — name, passport number.
- Ticket (T) — ticket number, price, upgrade desired flag, personalized per passenger-flight.
- PassengerAircraft (PA) — A subtype, passenger transport only, number of seats.
- SeatCategory (SC) — designation, entertainment program flag, seat count.
- Airline (AL) — name.
- FlightAttendant (FA) — name, employment date, chief steward/stewardess flag.
- Pilot (PI) — name, employment date, license.
- Airport (AP) — name, address, number of runways.

## Relationships

- it/PA —|> it/A (specialization).
- it/A 1 -> 1..* it/F (performs).
- it/P 0..* <-> 1..* it/F (participation), having exactly 1 it/T per it/P-it/F pair.
- it/PA 1 -> 0..* it/SC (seat categories).
- it/T 1 -> 1 it/SC (specific category).
- it/A 1 -> 0..1 it/AL (membership).
- it/AL 1 -> 1..* it/FA (employment).
- it/AL 1 -> 1..* it/PI (employment).
- it/F 1 -> 1..* it/FA (work assignment).
- it/F 1 -> 1 it/PI (captain role, it/PI flies its it/A).
- it/F 1 -> 1..2 it/PI (co-pilot role, other pilots, distinct from captain).
- it/A 1 -> 0..1 it/AP (home airport).
- it/F 1 -> 1 it/AP (departure airport).
- it/F 1 -> 1 it/AP (destination airport).
