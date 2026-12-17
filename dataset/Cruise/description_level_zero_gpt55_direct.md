## Classes

Provider — name, location.  
Cruise — number, name, start date, end date.  
Employee — name, social security number.  
Guest — name, VIP status (VIP or not).  
Ship — name, number of decks, length, number of passengers.  
Booking — unique booking number, booking date.  
TravelAgency — name, address.  
DestinationArea — name, sea name.  
Show — title, duration.  
Ticket — no stated attributes.  

## Relationships

Cruise — Provider, 1 -> 1 (specific provider; organizer role).  
It — Employee, 1 -> many (employee requirement).  
It — Guest, several -> several (participation; it has several guests; they can take several cruises).  
They — Ticket, 1 -> 0..* (any number; max 1 per Cruise).  
Cruise — Booking, 1 -> 1 (booking record for it).  
Booking — TravelAgency, 1 -> 1 (agency; cruise booking via it).  
Cruise — DestinationArea, 1 -> 1 (specific area; always heads for it).  
It — Show, 1 -> several (show offer to guests).  
It — Ticket, 1 -> several, each belonging to exactly one Cruise (issue: several for it).  
Ship — it, 1 -> 0..* (possible use: different cruises).
