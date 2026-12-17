## Classes
- Provider: name, location
- Cruise: number, name, start date, end date
- Employee: name, social security number
- Guest: name, VIP
- Ship: name, number of decks, length, number of passengers
- travel agency: name, address
- Booking: booking number, booking date
- destination area: name, sea
- Show: title, duration
- Ticket

## Relationships
- Provider organizes Cruise
- Cruise requires many Employees
- Cruise–Guest many-to-many
- Ship used for many Cruises
- Cruise booked via travel agency, Booking
- Cruise heads for destination area
- Cruise offers many Shows
- Cruise has many Tickets; Ticket belongs to one Cruise
- Guest has many Tickets, one per Cruise
