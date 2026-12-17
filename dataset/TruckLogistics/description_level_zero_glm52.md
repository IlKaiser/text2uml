## Classes

- **Location** — address, drivers, vehicles
- **Driver** — firstName, lastName
- **Vehicle** — vehicleNumber (superclass of Truck, Car, Van)
- **Truck** — weight (subclass of Vehicle)
- **Car** — seats (subclass of Vehicle)
- **Van** — (subclass of Vehicle)
- **Order** — origin, destination, dateOfExecution

## Relationships

- Location contains Drivers (1 -> 0..*), with first and last names.
- It also contains Vehicles (1 -> 0..*).
- They are specialized into Truck, Car, and Van (generalization, 1 -> 1 each).
- Order is carried out by Drivers (1 -> 1..*), (at most one Order per Driver at any time).
- It has an origin Location (1 -> 1).
- It has a destination Location (1 -> 1).
- Vehicle is assigned up to one Driver (0..1 -> 1), (records which vehicles are driven by which driver).
