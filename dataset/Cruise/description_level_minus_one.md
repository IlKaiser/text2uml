## Classes
- Provider (providercompany): name, location
- Cruise: cruisenumber, name, startDate, endDate
- Employee: name, ssn
- Guest: name, VIP
- Ship: name, deckcount, lenght, passengercount
- TravelAgency: name, address
- Booking: bookingNumber, bookingDate
- DestinationArea: name, sea
- Show: title, duration
- Ticket

## Relationships
- Provider organizes Cruise
- Cruise requires many Employees
- Guest takes many Cruises; Cruise has many Guests
- Ship used for many Cruises
- Cruise booked via TravelAgency (Booking)
- Cruise heads DestinationArea
- Cruise offers many Shows
- Cruise issues many Tickets; Ticket belongs one Cruise
- Guest has many Tickets, one per Cruise
