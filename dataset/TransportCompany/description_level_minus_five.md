## Classes
- employee: name, social security number
- driver (employee) ~60
- planner (employee): username, password
- administrative staff (employee): username, password, field of activity
- customer: name, billing address
- vehicle: license plate number, mileage
- refrigerated truck, small van, loading platform, box truck
- repair: duration, cost (repair/inspection)
- repair shop: name, address
- order: comment, pick-up address, delivery address, start, finish
- partner company: name, address

## Relationships
- driver 1 — employee 1 subtype
- planner 1 — employee 1 subtype
- administrative staff 1 — employee 1 subtype
- refrigerated truck 1 — vehicle 1 subtype
- small van 1 — vehicle 1 subtype
- loading platform 1 — vehicle 1 subtype
- box truck 1 — vehicle 1 subtype
- driver 1 — order 0..* assigned/completed
- order 1 — vehicle 1 completed with
- planner 1 — order 0..* assigns to vehicle
- vehicle 1 — repair 0..* repaired/inspected
- repair 0..* — repair shop 1
- repair 0..* — employee 1 took vehicle
- order 0..* — customer 1 client
- order 0..* — administrative staff 0..1 placed with
- order 0..* — partner company 0..1 placed with
