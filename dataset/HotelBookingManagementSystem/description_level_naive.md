## HMBS – Hotel Booking System Specification

**Travellers and Registration**

Business travellers use HMBS to book special accommodation deals from participating hotels. To register, a traveller provides:
- Name
- Billing information (including company name and address)
- Optional travel preferences (e.g. breakfast included, free wifi, 24/7 front desk)

**Searching for Accommodation**

When searching, the traveller specifies:
- City
- Arrival and departure dates
- Number of rooms
- Room type (e.g. single, double, twin)
- Minimum hotel rating (stars)
- Tentative budget (maximum cost per night)
- Optionally, further travel preferences to filter the results

HMBS then lists all available hotel offers for the given travel period. The traveller may either create a *preliminary booking* or complete a booking in the regular way.

**Preliminary Bookings**

For a preliminary booking, HMBS forwards the booking's key parameters — price, city area, hotel rating, key preferences, and a unique booking identifier — to other hotels, so they can compete for the traveller with special offers over the next 24 hours. After this 24-hour deadline, HMBS sends the five best special offers to the traveller, who may either switch to a new offer or keep the original preliminary booking.

**Finalizing a Booking**

In both cases, the traveller must provide credit card information to finalize the booking. Each finalized booking is either:
- **Pre-paid** — paid immediately and non-reimbursable, or
- **Paid at hotel** — paid by the traveller during the stay.

A finalized booking must be confirmed by the hotel within 24 hours. If it is not, HMBS cancels the booking and, for a pre-paid booking, reimburses the traveller.

**Cancellations**

A booking may include a cancellation deadline:
- Cancelling a confirmed booking *before* the deadline has no consequences.
- Cancelling *after* the deadline charges the traveller for one night's accommodation.

If the hotel cancels a confirmed booking, it must offer the traveller financial compensation.

HMBS stores all of a traveller's past bookings to calculate a reliability rating.

**Hotels**

Each hotel is located in a city at a particular address and may be run by a hotel chain. A hotel may:
- Announce its available room types for a given period in HMBS
- Inform HMBS when a room type is fully booked
- Provide special offers when competing for a preliminary booking
- Send a confirmation to the traveller once a booking is finalized

For preliminary bookings, HMBS sends the booking information to competitor hotels together with the traveller's preferences and reliability rating; these competitors may then provide special offers.
