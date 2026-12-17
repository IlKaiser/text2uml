## Classes

- **Sober** — taxi company, operates own fleet, deploys self-driving cars, tracks car owners, offers ride-hailing and ride-sharing, negotiates fees, pledges tree planting
- **SelfDrivingCar** — self-driving cab, Sober-owned or owner-registered, provides taxi services
- **CarOwner** — registers car as Sober cab, tracked by Sober
- **Customer** — hails/requests cabs, uses ride-hailing or ride-sharing, may be lead customer (pays), may trigger tree planting at 20 ride-share uses
- **RideHailingService** — immediate on-demand, time-and-distance-based fee, max 6 passengers, stores pick-up/drop-off time and location, ride duration, distance, number of passengers, fee, request type (App or hand-waving), lead customer number and name
- **RideSharingService** — carpooling, requires planning, flexible/negotiated upfront fee (more customers = lower fee per customer), max 10 passengers, stores pick-up/drop-off time and location, ride duration, distance, number and names of all customers
- **SoberApp** — one-tap request, estimated wait time, arrival notification
- **ImageRecognitionSystem** — deep-learning based, identifies hand-wave gesture as cab request
- **Accident** — date, location, damage amount, per car
- **Tree** — eco-friendly incentive, planted per customer at 20 ride-share bookings

## Relationships

- Sober operates its own fleet of SelfDrivingCars (1 -> 0..*).
- CarOwner registers a SelfDrivingCar as a Sober cab (1 -> 0..*), the car providing taxi services when its owner is not using it.
- Sober tracks CarOwner (1 -> 0..*).
- Sober offers RideHailingService (1 -> 0..*) and RideSharingService (1 -> 0..*).
- Customer requests RideHailingService via SoberApp (0..* -> 0..*), receiving an estimated wait time and an arrival notification with one tap.
- Customer requests RideHailingService via hand-waving (0..* -> 0..*), the wave gesture identified by ImageRecognitionSystem as a cab request.
- RideHailingService has one lead Customer (0..* -> 1), the one who pays, with number and name stored.
- RideHailingService carries passengers (0..* -> 1..6), max six.
- RideSharingService carries multiple Customers (0..* -> 1..10), max ten, all names stored.
- RideSharingService fee is negotiated between Sober and its Customers (1 -> 0..*), more customers per cab meaning a lower fee per customer.
- Sober plants a Tree for each Customer (1 -> 0..*) who books 20 uses of the ride-sharing service.
- SelfDrivingCar has Accidents (1 -> 0..*), each storing date, location, and damage amount.
