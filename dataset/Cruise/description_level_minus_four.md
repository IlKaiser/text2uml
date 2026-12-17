## Classes
- Provider: name, location
- Cruise: number, name, start date, end date
- Employee: name, social security number
- Guest: name, VIP
- Ship: name, number of decks, length, number of passengers
- TravelAgency: name, address
- Booking: booking number, booking date
- DestinationArea: name, sea name
- Show: title, duration
- Ticket

## Relationships
- Provider organizes Cruise
- Cruise requires many Employee
- Guest takes part in Cruise (M:N)
- Ship used for many Cruise
- TravelAgency books Cruise via Booking
- Cruise heads for DestinationArea
- Cruise offers Show
- Cruise issues several Ticket
- Ticket belongs one Cruise
- Guest has many Ticket, one per Cruise
