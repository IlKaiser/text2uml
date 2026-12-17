## Classes

- **Driver** — name, social security number
- **Employee** — name, social security number (general base for planners and administrative staff)
- **Planner** — username, password (subtype of Employee, can log in)
- **AdministrativeStaff** — username, password, field of activity (subtype of Employee, can log in)
- **Customer** — name, billing address
- **Vehicle** — license plate number, mileage, type (refrigerated truck, small van, loading platform, box truck)
- **RepairShop** — name, address
- **Repair** — duration, cost (covers repair or inspection)
- **Order** — comment, start time, finish time, pick-up address, delivery address, package size, needed vehicle type
- **PartnerCompany** — name, address

## Relationships

- Employee (1 -> 0..*) Repair, with it being the one who took the vehicle to the shop.
- Repair (* -> 1) RepairShop, linking each to its shop.
- Vehicle (1 -> 0..*) Repair, for those needing repair or inspection.
- Driver (1 -> 0..*) Order, with them assigned to each.
- Customer (1 -> 0..*) Order, as the client for each.
- Planner (1 -> 0..*) Order, assigning it to a vehicle.
- Order (* -> 1) Vehicle, determined by the planner based on package size and needed vehicle type.
- Driver (1 -> 0..*) Order, completing it with a specific vehicle.
- Order (* -> 1) Vehicle, recording which one completed it.
- Order placed with AdministrativeStaff (0..1) or PartnerCompany (0..1), as the channel through which it was placed.
