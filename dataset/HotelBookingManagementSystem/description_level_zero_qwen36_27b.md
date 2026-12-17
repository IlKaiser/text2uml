**Classes**
Traveller — name, billing information, optional travel preferences, credit card details, reliability rating, search criteria (city, dates, rooms, type, rating, budget)
HMBS — booking platform, offer aggregator, rating calculator, cancellation manager
Hotel — physical address, city location, chain affiliation, room inventory, confirmation handler
HotelChain — corporate operator for affiliated hotels
City — geographic location for hotel placement
Booking — unique identifier, price, area, rating, preferences, payment status, confirmation status, cancellation deadline
SpecialOffer — competitive bid, 24-hour validity window, top-five selection criteria
RoomType — single, double, twin, availability period, occupancy status
TravelPreferences — amenity filters, search parameters
BillingInformation — personal name, company name, mailing address
CreditCardInformation — payment authorization for finalization
ReliabilityRating — historical performance metric derived from past bookings
CancellationDeadline — temporal boundary triggering 1-night charge
FinancialCompensation — monetary remedy for hotel-initiated cancellations

**Relationships**
Traveller (0..* -> 1) HMBS, (name, billing details) required, optional preferences in storage, it forwards key parameters to competitors, it sends five best offers, it stores past booking information, it calculates reliability ratings, it cancels unconfirmed reservations, it reimburses pre-paid transactions.
HMBS (1 -> 0..*) Hotel, (preliminary booking parameters, traveller preferences, reliability ratings) in transit, they compete with special offers, they confirm finalized reservations, they announce room availability, they notify full occupancy, they offer financial compensation.
Hotel (0..* -> 0..*) SpecialOffer, (competitive bids, price details, rating details) in submission within a 24-hour window, (top-five list selection, original requester delivery) in effect.
Traveller (0..* -> 0..*) Booking, (preliminary status, finalized status) in selection, credit card information in provision for finalization, (immediate pre-payment, stay-period payment) in choice, it establishes a cancellation deadline, it triggers a 1-night accommodation fee upon post-deadline termination.
Hotel (0..* -> 0..*) Booking, confirmation required within 24 hours, platform cancellation in effect upon deadline miss, pre-payment reimbursement in process, it issues financial compensation for hotel-initiated termination.
Booking (0..* -> 0..1) CancellationDeadline, temporal boundary in place, 1-night accommodation fee in charge for post-deadline termination, it, governing financial consequences, remains active.
HMBS (1 -> 0..*) ReliabilityRating, historical performance metric in derivation from stored past booking history, it in attachment to the traveller profile, it influences competitor bidding.
Hotel (0..* -> 1) City, specific address in occupation, geographic placement in record, it hosts the physical property.
Hotel (0..* -> 0..1) HotelChain, corporate operator affiliation in record, optional management structure in application, it oversees multiple properties.
Hotel (0..* -> 0..*) RoomType, availability periods in announcement, occupancy status in update, (single, double, twin) categories in list, it manages inventory levels.
Traveller (0..* -> 0..*) TravelPreferences, amenity filters in application to search results, (breakfast, wifi, front desk) options in selection, it refines displayed hotel offers.
Traveller (0..* -> 1) BillingInformation, personal name in record, company name in capture, mailing address in storage, it supports registration requirements.
Traveller (0..* -> 1) CreditCardInformation, payment authorization in provision for finalization, financial details in security, it enables booking completion.
Hotel (0..* -> 0..1) FinancialCompensation, monetary remedy in issue for confirmed booking cancellations, financial loss protection in assurance, it satisfies contractual obligations.
