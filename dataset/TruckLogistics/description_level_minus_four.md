## Classes
- Location: address
- Driver: firstName, lastName
- Vehicle: vehicleNumber
- Truck: weight
- Car: seats
- Van
- Order: date of execution

## Relationships
- Location has Driver
- Location has Vehicle
- Truck is-a Vehicle
- Car is-a Vehicle
- Van is-a Vehicle
- Driver carries out Order (Driver max 1; Order ≥1 Driver)
- Order origin Location
- Order destination Location
- Vehicle driven by Driver (up to 1)
