## Classes

- Sober — new 100% technology-driven taxi company, self-driving cab/taxi services, own fleet plus owner-registered cabs.
- SelfDrivingCab — self-driving car/cab, Sober fleet cab or owner-registered Sober cab, taxi service availability during owner non-use.
- CarOwner — person, owner record for owner-registered Sober cab.
- Customer — taxi service user, cab requester, ride-share booker, number/name record.
- CabRequest — ride-hail request, immediate on-demand, type (Sober App or hand-waving).
- SoberApp — app request channel, one tap on screen, request from anywhere, estimated wait time, car-arrival notification.
- ImageRecognitionSystem — Sober deep-learning based image recognition system, wave gesture identification as cab request.
- RideHailUse — ride-hailing service use, pickup/drop-off time, pickup/drop-off location, ride duration, distance, passenger count, fee, request type, lead customer number/name, time- and distance-based fee, max passengers 6.
- RideShareUse — ride-sharing/carpooling service use, careful planning required, cost/traffic-congestion/carbon-footprint reduction aim, pickup/drop-off time, pickup/drop-off location, ride duration, distance, customer count and names, Sober/customer upfront negotiated fee, flexible pricing (more customers per cab = lower fee per customer), max passengers 10.
- TreePlantingPledge — eco-friendly incentive, one tree planting per customer at 20 booked ride-share uses.
- Accident — accident record, date, location, damage amount per car, self-driving technology novelty risk (not 100% ruled out).

## Relationships

- Sober 1 -> 0..* SelfDrivingCab, its own fleet operation and self-driving cab service deployment.
- Sober 1 -> 0..* CarOwner, its owner records for owner-registered cab cases.
- CarOwner 1 -> 0..* SelfDrivingCab, private car registration as Sober cab, taxi service during owner non-use.
- Sober 1 -> 0..* RideHailUse, its ride-hailing service offer.
- Sober 1 -> 0..* RideShareUse, its ride-sharing/carpooling service offer.
- RideHailUse 1 -> 1 SelfDrivingCab, pickup-to-destination trip in one cab.
- RideShareUse 1 -> 1 SelfDrivingCab, planned shared trip in one cab.
- RideHailUse 1 -> 1 Customer, lead payer role, number/name stored.
- RideHailUse 1 -> 1 CabRequest, immediate on-demand request, type (Sober App or hand-waving).
- Customer 1 -> 0..* CabRequest, ride-hail cab requests, app one-tap from anywhere or hand-waving at a Sober cab in transit.
- SoberApp 1 -> 0..* CabRequest, app channel, estimated wait time and car-arrival notification to customer.
- ImageRecognitionSystem 1 -> 0..* CabRequest, hand-waving channel, wave gesture identified as cab request.
- RideShareUse 1 -> 1..10 Customer, all customer numbers/names stored, max passengers 10.
- Customer 1 -> 0..* RideShareUse, booked uses, 20-use threshold for tree incentive.
- Sober 1 -> 0..* TreePlantingPledge, pledge action, one tree per eligible customer.
- Customer 1 -> 0..* TreePlantingPledge, eligibility via 20 booked RideShareUse records.
- SelfDrivingCab 1 -> 0..* Accident, date/location/damage amount per car.
