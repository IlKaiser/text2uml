## Classes
- Location: address
- Driver: firstName, lastName
- Vehicle: vehicleNumber
- Truck/transporter: weight/tonnage
- Car/passengercar: seats
- Van
- Order/assignment: dateOfExecution

## Relationships
- Location has Drivers, Vehicles
- Truck, Car, Van isa Vehicle
- Order carried out by Driver (≥1); Driver carries ≤1 Order/assignment at a time
- Order has origin Location, destination/to Location
- Vehicle driven by ≤1 Driver
