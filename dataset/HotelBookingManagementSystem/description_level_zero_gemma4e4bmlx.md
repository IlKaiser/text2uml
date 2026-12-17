Classes
Traveller — name, billing information (company name, address), optional travel preferences, past booking info (for reliability rating)
HBMS — lists offers, forwards parameters, sends special offers, stores data
Hotel — location (City, Address), available room types, fully booked status
City — address
HotelChain — runs hotels
Offer — price, city area, hotel rating, key preferences, unique booking identifier
Booking — finalized/preliminary state, payment type (pre-paid or at hotel), cancellation deadline, credit card info

Relationships
Traveller -> Booking (1 -> 0..*) (a finalized one can be pre-paid or paid at its location)
Hotel -> City (1 -> 1) (it is located at a particular address)
HotelChain -> Hotel (1 -> 0..*) (they run many hotels)
HBMS -> Offer (1 -> 0..*) (it lists all available offers for the given travel period)
Traveller -> HBMS (1 -> 1) (he registers by providing his details)
Booking -> Hotel (1 -> 1) (it needs confirmation from its hotel within 24 hours)
HBMS -> Offer (1 -> 0..*) (it sends five best special offers to the traveller after a 24-hour deadline)
Preliminary Booking -> Hotel (1 -> 0..*) (it is forwarded to competitor hotels for competition)
