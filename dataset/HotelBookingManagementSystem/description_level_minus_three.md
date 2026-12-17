## Classes
- **HMBS/HBMS**: system; stores past booking information
- **Traveller**: name, billing information(company name, address), travel preferences(breakfast included, free wifi, 24/7 front desk), reliability rating, credit card information
- **Search**: city, date of arrival, date of departure, number of needed rooms, number of rooms, type of rooms(single, double, twin), minimum hotel rating(stars), budget(max cost per night), travel preferences
- **Offer**: available, travel period
- **special offer**: within 24 hours; five best
- **Booking**: booking identifier, price, city area, hotel rating, key preferences, cancellation deadline
  - preliminary booking
  - finalized booking: pre-paid | paid at hotel; confirmed within 24h; 1-night accommodation charge after deadline
- **Hotel**: city, address, types of rooms(period), fully booked
- **hotel chain**
- **confirmation**

## Relationships
- Traveller registers to HBMS
- Traveller searches → HBMS lists available Offers of Hotels for travel period
- Traveller creates preliminary booking or completes booking
- HBMS forwards booking info(price, city area, hotel rating, key preferences, booking identifier)+preferences+reliability rating to competitor hotels (24h)
- competitor hotels provide special offer
- HBMS sends five best special offers → Traveller switches or proceeds with preliminary booking
- Booking finalized with credit card information
- Hotel confirms finalized booking within 24h; else HBMS cancels+reimburses pre-paid
- Traveller cancels confirmed booking before deadline→no consequence; after→1-night charged
- Hotel cancels confirmed booking→financial compensation to Traveller
- Hotel located in city at address, run by hotel chain
- Hotel announces types of rooms / informs fully booked to HBMS
