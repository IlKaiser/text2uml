### Classes
Sober — taxi company deploying self-driving cars, operating fleet, tracking registered car owners, offering ride-hailing and ride-sharing services, pledging trees
Car — self-driving cab, fleet-owned or registered by owner, carrying passengers, storing accident dates, locations, damage amounts
Car Owner — registering personal vehicles for taxi services during unused periods
Customer — hailing cabs, negotiating fees, booking rides, paying as lead customer, receiving tree pledges
Ride-Hail — immediate on-demand service, requested via app or hand-wave, storing pick-up/drop-off times/locations, duration, distance, passenger count, fee, request type, lead customer details, max six passengers
Ride-Share — planned carpooling service, reducing costs/congestion/carbon, storing pick-up/drop-off times/locations, duration, distance, customer names/numbers, upfront negotiated fee, max ten passengers
Accident — recording dates, locations, damage amounts per car
Tree — planted per customer booking twenty ride-shares
Sober App — enabling one-tap requests, providing estimated wait times, sending arrival notifications
Image Recognition System — deep-learning based, identifying hand-wave gestures as cab requests

### Relationships
Sober (1 -> 0..*) operates Cars, fleet-owned units plus registered vehicles, maintaining full control over deployment schedules.
Car Owners (1 -> 0..*) register them, personal vehicles available during idle periods, (tracked for service eligibility).
Customers (0..* -> 0..*) request Ride-Hails, immediate on-demand trips, (triggered via app taps or hand-waves).
They (0..* -> 0..*) book Ride-Shares, planned carpooling journeys, (fees negotiated upfront with volume discounts).
Ride-Hails (0..* -> 0..*) utilize them, self-driving cabs, (storing pick-up/drop-off times/locations, duration, distance, passenger count, fee, request type, lead customer details, max six passengers).
Ride-Shares (0..* -> 0..*) utilize them, eco-friendly transport, (recording journey metrics, customer names/numbers, upfront fees, max ten passengers).
They (1 -> 0..*) experience Accidents, collision events, (logging dates, locations, damage amounts per vehicle).
Customers (1 -> 0..*) earn Trees, environmental incentives, (awarded after twenty ride-share bookings).
Sober App (1 -> 0..*) processes them, digital requests, (providing estimated wait times and arrival notifications).
Image Recognition System (1 -> 0..*) interprets them, visual gestures, (converting hand-waves into valid cab requests).
