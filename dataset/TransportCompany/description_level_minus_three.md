## Classes
- Employee: name, social security number
- Driver
- Planner: username, password
- administrative staff: username, password, field of activity
- Customer: name, billing address
- Vehicle: license plate number, mileage; types: refrigerated truck, small van, loading platform, box truck
- repair shop: name, address
- Repair: duration, cost
- Order: comment, start, finish, pick-up address, delivery address, package size, vehicle type
- partner company: name, address

## Relationships
- Employee generalizes Driver, Planner, administrative staff
- Vehicle undergoes Repair at repair shop; Employee took vehicle
- Planner assigns Order to Vehicle
- Driver completes Order with Vehicle
- Customer is client of Order
- Order placed with administrative staff or partner company
