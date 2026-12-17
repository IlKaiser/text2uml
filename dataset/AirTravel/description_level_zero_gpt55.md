## Classes

Aircraft — name, type, yearOfManufacture, nextInspectionDate.  
Flight — flightNumber, date.  
Passenger — name, passportNumber.  
Ticket — personalized passenger-flight ticket, ticketNumber, price, upgradeDesired flag.  
PassengerAircraft — Aircraft subtype, passenger transport only, numberOfSeats.  
SeatCategory — designation, entertainmentProgram flag, seatCount.  
Airline — name.  
FlightAttendant — name, dateOfEmployment, chiefStewardOrStewardess flag.  
Pilot — name, dateOfEmployment, license.  
Airport — name, address, numberOfRunways.  

## Relationships

PassengerAircraft to Aircraft, 1 -> 1, generalization (it as subtype, passenger transport only).  
Aircraft to Flight, 1 -> 1..*, it performs several of them.  
Passenger to Flight, 0..* -> 1..*, taking part via Ticket (personalized per passenger-flight).  
Ticket to Passenger, 1 -> 1, it is personalized for one of them.  
Ticket to Flight, 1 -> 1, it is stored for one of them.  
PassengerAircraft to SeatCategory, 1 -> 0..*, it can have several of them.  
Ticket to SeatCategory, 1 -> 1, it is for one specific category.  
Aircraft to Airline, 1 -> 0..1, it can be part of one of them.  
Airline to FlightAttendant, 1 -> 1..*, it employs several of them.  
Airline to Pilot, 1 -> 1..*, it employs several of them.  
Flight to FlightAttendant, 1 -> 1..*, several of them work on it.  
Flight to Pilot, 1 -> 1 captain and 1 -> 1..2 co-pilots, captain flies its aircraft, co-pilots are other pilots.  
Aircraft to Airport, 1 -> 0..1, it can have one home airport.  
Flight to Airport, 1 -> 1, it has one departure airport.  
Flight to Airport, 1 -> 1, it has one destination airport.
