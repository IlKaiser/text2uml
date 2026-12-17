## Classes
- Location: address
- Driver: first name, last name
- Vehicle: vehicle number
- Truck: weight
- Car: number of seats
- Van
- Order: date of execution

## Relationships
- Location has Drivers, Vehicles
- Truck, Car, Van : Vehicle
- Driver carries out Order (max 1 at a time)
- Order: origin Location, destination Location, ≥1 Driver
- Vehicle driven by ≤1 Driver
