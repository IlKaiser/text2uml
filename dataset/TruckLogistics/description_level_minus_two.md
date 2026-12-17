## Classes
- Location: address
- Driver: firstName, lastName
- Vehicle: vehicleNumber
- Truck: weight
- Car: seats
- Van
- Order: dateOfExecution

## Relationships
- Location has Drivers, Vehicles
- Truck, Car, Van : Vehicle subtypes
- Order carried out by Driver (≥1); Driver carries ≤1 Order at a time
- Order has origin, destination Location
- In addition system manages Orders, records Vehicle driven by ≤1 Driver
