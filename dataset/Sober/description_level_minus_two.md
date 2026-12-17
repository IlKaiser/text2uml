## Classes
- Cab: self-driving; Sober-owned or owner-registered
- CarOwner
- Customer: number, name
- Service: taxi; ride-hailing, ride-sharing
- RideHail: hailing immediate/on-demand; pickup/dropoff time, pickup/dropoff location, duration, distance, #passengers(max6), fee, requestType(SoberApp|hand-waving); leadCustomer=payer
- RideShare (carpooling): planning; pickup/dropoff time, pickup/dropoff location, duration, distance, #passengers(max10), customer names, negotiated upfront fee(flexible pricing)
- Accident: date, location, damage amount

## Relationships
- CarOwner registers Cab
- Cab provides Service: RideHail, RideShare
- Customer uses RideHail (lead pays), RideShare (many)
- RideHail request via SoberApp or hand-waving (image recognition wave gesture)
- Cab involved in Accident
- Tree planted per customer booking 20 RideShare uses
