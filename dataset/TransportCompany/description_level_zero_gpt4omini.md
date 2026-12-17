## Classes
- Driver — name, social security number.
- Employee — name, social security number, username, password, field of activity.
- Customer — name, billing address.
- Vehicle — type, license plate number, mileage.
- RepairShop — name, address.
- Order — comment, start time, finish time, pick-up address, delivery address.

## Relationships
- Driver, many Orders (1 -> 0..*), each assigned to it.
- Employee, many Orders (1 -> 0..*), each placed with it.
- Customer, many Orders (1 -> 0..*), each order has it.
- Planner, many Orders (1 -> 0..*), each assigned by it.
- Vehicle, many Orders (1 -> 0..*), each order requires it.
- Vehicle, many Repairs (1 -> 0..*), each needing repair or inspection.
- RepairShop, many Repairs (1 -> 0..*), each repair conducted by it.
