## Classes
- Sober: taxi company; self-driving car fleet
- car/cab: self-driving; Sober-owned or registered
- car owner
- Customer: number, name
- ride-hailing: time of pick-up, time of drop-off, location of pick-up, location of drop-off, ride duration, distance, number of passengers(maximum number of passengers 6), fee, type of request(Sober App|hand-waving), lead customer(pays); on-demand, estimated wait time, arrival notification
- ride-sharing(carpooling): time of pick-up, time of drop-off, location of pick-up, location of drop-off, ride duration, distance, number of passengers(maximum number of passengers 10), all customers names, upfront negotiated fee(flexible pricing); reduce cost/congestion/carbon footprint; tree per 20 bookings
- Sober App: one-tap request
- image recognition system: deep-learning, wave gesture as cab request
- accident: accident date, location, damage amount

## Relationships
- car owner registers car as Sober cab
- car provides taxi service (ride-hail/ride-share)
- Customer uses service
- ride-hail one lead customer; ride-share many customers
- request via Sober App or image recognition system
- accident per car
