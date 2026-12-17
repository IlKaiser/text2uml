## Classes
- **HBMS**: books special accommodation deals
- **Traveller** (business): name, billing information (company name, address), travel preferences (breakfast included, free wifi, 24/7 front desk), reliability rating, credit card information
- **Search**: city, arrival date, departure date, number of rooms, room type (single, double, twin), min hotel rating (stars), budget (max cost/night), travel preferences
- **Offer**: available, travel period
- **SpecialOffer**: from competitor hotels, 24-hour
- **Booking**: booking identifier, price, city area, hotel rating, key preferences, cancellation deadline
  - Preliminary booking (case)
  - Finalized booking: pre-paid (immediate, non-reimbursable) | paid at hotel (during stay); confirmed by hotel 24h
- **Hotel**: city, address; participating/competitor
- **HotelChain**
- **Room type**: available for period, fully booked
- **Confirmation**

## Relationships
- Traveller registers to HBMS
- Traveller searches → HBMS lists available Offers of Hotels for travel period
- Traveller creates Preliminary booking OR completes Booking regularly
- In case of Preliminary booking: HBMS forwards key params (price, city area, hotel rating, key preferences, booking identifier) + preferences + reliability rating to competitor Hotels
- Competitor Hotels compete with SpecialOffer within 24 hours
- After 24-hour deadline, HBMS sends 5 best SpecialOffers to Traveller → switch or keep preliminary booking
- Traveller provides credit card information to finalize Booking
- Hotel confirms Finalized booking within 24 hours; else HBMS cancels + reimburses (in case pre-paid)
- Hotel sends Confirmation to Traveller
- Traveller cancels confirmed Booking: before deadline → no consequence; after → charged 1-night accommodation
- Hotel cancels confirmed Booking → financial compensation to Traveller
- HBMS stores past booking information → calculates reliability rating
- Hotel located in City, run by HotelChain
- Hotel announces available Room types for period; informs HBMS when fully booked
