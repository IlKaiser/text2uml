## Classes

- **BusinessTraveller** — name, billing information (company name, address), optional travel preferences (breakfast included, free wifi, 24/7 front desk), credit card information, reliability rating
- **HMBS** — system managing bookings, searches, offers, preliminary booking forwarding, reliability rating calculation, cancellation, reimbursement
- **Hotel** — city, address, available room types per period, room type fully booked status, confirmation within 24 hours, financial compensation for cancelled confirmed bookings
- **HotelChain** — optionally runs hotels
- **Booking** — unique booking identifier, price, city area, hotel rating, key preferences, status (preliminary or regular/finalized), payment type (pre-paid or paid at hotel), cancellation deadline, confirmation status
- **SpecialOffer** — provided by competitor hotels within 24 hours, five best sent to traveller, switch option
- **RoomType** — single, double, twin
- **SearchCriteria** — city, arrival date, departure date, number of rooms, room type, minimum hotel rating (stars), tentative budget (max cost per night), optional travel preferences
- **City** — location of hotel

## Relationships

- BusinessTraveller registers with HMBS (1 -> 1), providing its name, billing information, and optional travel preferences.
- It searches for accommodation via HMBS (1 -> 0..*), specifying SearchCriteria including city, dates, room count, room type, minimum rating, budget, and optional preferences.
- HMBS lists available offers of hotels for a given travel period (1 -> 0..*), and it can either create a preliminary booking or complete a regular booking.
- It forwards preliminary booking key parameters (price, city area, hotel rating, key preferences, unique booking identifier) to competitor hotels (1 -> 0..*), enabling them to compete with special offers within 24 hours.
- HMBS sends the five best special offers to the traveller after the 24-hour deadline (1 -> 0..5), and they can switch to a new one or proceed with the original preliminary booking.
- BusinessTraveller provides credit card information to finalize a booking (1 -> 1), with each finalized one being either pre-paid (paid immediately, non-reimbursable) or paid at hotel (paid during stay).
- Hotel confirms a finalized booking within 24 hours (1 -> 1).
- Booking may contain a cancellation deadline (0..1 -> 1); the traveller cancelling a confirmed one before it has no consequences, and cancelling after it incurs a 1-night accommodation charge.
- HMBS stores all past booking information for a traveller (1 -> 0..*), calculating their reliability rating.
- Hotel is located in a city at a particular address (1 -> 1), and is possibly run by a HotelChain (0..1 -> 1).
- It announces available room types for a given period to HMBS (1 -> 0..*), and informs it when a particular one is fully booked.
- HMBS sends preliminary booking information to competitor hotels together with the traveller's preferences and their reliability rating (1 -> 0..*), and they may then provide a special offer (0..* -> 0..*).
- Hotel sends a confirmation to the traveller once a booking is finalized (1 -> 1).
- HMBS cancels a completed booking not confirmed by the hotel within 24 hours (1 -> 1), reimbursing them in case of a pre-paid one.
- It may cancel a confirmed booking (0..1 -> 1), and must offer financial compensation to the traveller.
