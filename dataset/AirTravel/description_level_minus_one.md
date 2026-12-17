## Classes
- aircraft/airplane: nmae/name, type, constructionyear, nextinspection
- passengeraircraft/passengerplane (aircraft): seatcount
- flight: flightnumber, date
- flightexecution
- passenger: name, passportnumber
- ticket: ticketid, price, upgrade
- seatcategory: description/designation, enterainment/entertainment, seatcount
- airline: name
- employee: flightattendant (name, startdate/employmentdate, purser/chief steward/stewardess), pilot (name, startdate, license)
- airport: nmae/name, address, runwaycount

## Relationships
- aircraft performs several flight
- passenger takes part in several flight (M:N); ticket per flight
- ticket for seatcategory
- passengeraircraft has several seatcategory
- aircraft part of airline
- airline employs flightattendant, pilot
- flightattendant works on flight
- pilot as captain flies aircraft; one/two other pilot as co-pilots
- aircraft has home airport
- flight has departure airport, destination airport
