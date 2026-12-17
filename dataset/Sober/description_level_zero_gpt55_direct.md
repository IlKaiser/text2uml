## Classes

- Sober — new taxi company, 100% technology-driven, self-driving cab-service provider, own fleet operator, ride-hailing and ride-sharing service offerer, tree-planting pledge owner.
- SoberCab — self-driving cab, Sober-owned fleet car or registered private car, taxi-service provider during owner non-use periods.
- CarOwner — person, registered private-car owner record.
- Customer/User — cab service customer, app user, hand-wave hailer, ride-hail lead payer role, ride-share booker role.
- SoberApp — ride-hail request channel, one-tap screen request from anywhere, estimated wait time delivery, car-arrival notification delivery.
- ImageRecognitionSystem — Sober deep-learning-based image recognition system, wave gesture identification as cab request.
- CabRequest — ride-hail request, type via Sober App or hand-waving, immediate on-demand request.
- RideHailServiceUse — ride-hailing use, customer pick-up-to-destination transport, pick-up/drop-off time, pick-up/drop-off location, ride duration, distance, passenger count, time-and-distance-based fee, request type, lead customer number and name, max passengers 6.
- RideShareServiceUse — ride-sharing/carpooling use, careful planning, cost reduction aim, traffic congestion reduction aim, carbon footprint reduction aim, pick-up/drop-off time, pick-up/drop-off location, ride duration, distance, customer count and names, upfront negotiated fee, flexible pricing, max passengers 10.
- Accident — accident record, date, location, damage amount per car, self-driving technology novelty risk context.

## Relationships

- Sober — SoberCab, 1 -> 0..*, it operates its own self-driving fleet.
- CarOwner — SoberCab, 1 -> 0..*, they register private cars as Sober cabs (registered private car: 1 owner; taxi services during owner non-use periods).
- Sober — RideHailServiceUse, 1 -> 0..*, it offers immediate on-demand ride-hailing.
- Sober — RideShareServiceUse, 1 -> 0..*, it offers ride-sharing/carpooling with careful planning.
- SoberCab — RideHailServiceUse, 1 -> 0..*, it provides ride-hail taxi service uses (each use: 1 cab).
- SoberCab — RideShareServiceUse, 1 -> 0..*, it provides ride-share taxi service uses (each use: 1 cab).
- Customer/User — CabRequest, 1 -> 0..*, they make ride-hail cab requests.
- CabRequest — RideHailServiceUse, 1 -> 1, it supplies the stored request type (Sober App or hand-waving).
- SoberApp — CabRequest, 1 -> 0..*, it supports app requests (one tap, from anywhere, estimated wait time, car-arrival notification).
- ImageRecognitionSystem — CabRequest, 1 -> 0..*, it supports hand-wave requests (passing cab gesture, deep-learning identification as cab request).
- RideHailServiceUse — Customer/User, 1 -> 1..6, it carries passengers (max 6; lead customer exactly 1, payer, number and name stored).
- RideShareServiceUse — Customer/User, 1 -> 1..10, it carries customers (max 10; count and names stored).
- Sober — Customer/User, 1 -> 0..*, it negotiates ride-share fees with them (upfront fee; flexible pricing: more customers per cab = lower fee per customer) and pledges one planted tree per customer at 20 booked ride-share uses.
- SoberCab — Accident, 1 -> 0..*, it has accident records per car (date, location, damage amount; accidents not 100% ruled out).
