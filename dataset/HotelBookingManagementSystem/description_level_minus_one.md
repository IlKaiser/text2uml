## Classes
- **HBMS** (hotelbookingmanager)
- **Traveller**: name, billinginformation (companyname, address, country), travelpreferences (breakfast, free wifi, 24/7 front desk), reliabilityrating, creditcardnumber
- **TravelSearch** (searchinfo, tripinfo): city, arrivaldate, departuredate, numberofrooms, roomtype (single/double/twin), minimum hotelrating (stars), budgetpernight, travelpreferences filter
- **Offer**: regularoffer, bestoffers, value
- **Booking** (bookinginfo): bookingid, price, cityarea, hotelrating, keypreferences, cancellationdeadline, bookingstatus, confirmationdate, paymenttype (pre-paid/paidathotel), paidamount
- **PreliminaryBooking**: 24h deadline, five bestoffers
- **SpecialOffer**
- **Confirmation**
- **Hotel**: city, address
- **hotelchain**: companyname
- **RoomType**: roomavailability, fully-booked, period

## Relationships
- Traveller registers to HBMS
- Hotels participate/offer deals via HBMS
- Traveller TravelSearch → HBMS lists available Offers for travelperiod
- Traveller creates PreliminaryBooking or completes regularoffer Booking
- HBMS forwards PreliminaryBooking key params + preferences + reliabilityrating → competitor Hotels
- Competitor Hotels compete with SpecialOffer within 24h
- HBMS sends five bestoffers → Traveller switches or keeps preliminary
- Traveller provides creditcardnumber to finalize Booking
- Hotel confirms finalized Booking within 24h (confirmationdate); else HBMS cancels + reimburses paidamount if pre-paid
- Cancel before cancellationdeadline → no consequence; after → 1-night charge
- Hotel cancels confirmed Booking → financial compensation to Traveller
- Hotel located in city/address, run by hotelchain
- Hotel announces/informs RoomType roomavailability & fully-booked to HBMS
- HBMS stores past bookinginfo → reliabilityrating
