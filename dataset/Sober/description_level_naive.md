# Sober: 100% Driven by Technology

Sober is a new taxi company that deploys self-driving cars to provide cab services. In addition to operating its own fleet of self-driving cabs, Sober lets people register their personal cars as Sober cabs, which then provide taxi services whenever the owners are not using them. For these registered cars, Sober also wants to track the **car owners**.

Sober offers two types of taxi service: **ride-hailing** and **ride-sharing**.

## Ride-Hailing

Ride-hailing is an immediate, on-demand service in which customers hail a taxi to be picked up and driven to their destination for a time- and distance-based fee. Requests can be made in two ways:

- **Sober App:** With one tap, a customer can request a cab from anywhere, receive an estimated wait time, and get a notification when the car arrives.
- **Hand-waving:** Users can wave at Sober cabs as they pass; Sober's deep-learning image recognition system identifies the wave gesture as a cab request.

For each ride-hail service, Sober wants to store:
- Time of pick-up and drop-off
- Location of pick-up and drop-off
- Ride duration
- Distance
- Number of passengers
- Fee
- Type of request (Sober App or hand-waving)
- Number and name of the **lead customer** (the one who pays)

The maximum number of passengers per ride-hail service is **six**.

## Ride-Sharing

Ride-sharing (also called carpooling) requires more careful planning and aims to reduce costs, traffic congestion, and carbon footprint. Because of this planning, Sober and its customers can negotiate the fee: more customers per cab means a lower fee per customer (**flexible pricing**). As an eco-friendly incentive, Sober pledges to plant a tree for each customer who books 20 uses of the ride-sharing service.

For each ride-share service, Sober wants to store:
- Time of pick-up and drop-off
- Location of pick-up and drop-off
- Ride duration
- Distance
- Number and names of all customers
- Upfront negotiated fee

The maximum number of passengers per ride-share service is **ten**.

## Accidents

Because self-driving technology is new, accidents cannot be fully ruled out. Sober wants to store the following per car:
- Accident date
- Location
- Damage amount
