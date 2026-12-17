## Classes
- Provider: name, location
- Cruise: number, name, startDate, endDate
- Employee: name, socialSecurityNumber
- Guest: name, VIP
- Ship: name, decks, length, passengers
- TravelAgency: name, address
- Booking: bookingNumber, bookingDate
- DestinationArea: name, sea
- Show: title, duration
- Ticket

## Relationships
- Provider organizes Cruise
- Cruise requires many Employee
- Guest takes part Cruise M:N
- Ship used for many Cruise
- Cruise booked via TravelAgency; Booking
- Cruise heads for DestinationArea
- Cruise offers many Show
- Cruise has many Ticket; Ticket belongs one Cruise
- Guest has many Ticket, one per Cruise
