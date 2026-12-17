## Classes
- employee: name, social security number
- driver
- planner: username, password
- administrative staff: username, password, field of activity
- customer: name, billing address
- vehicle: license plate number, mileage
- refrigerated truck
- small van
- loading platform
- box truck
- repair shop: name, address
- repair: duration, cost
- order: comment, start, finish, pick-up address, delivery address
- partner company: name, address

## Relationships
- driver-employee isA; planner-employee isA; administrative staff-employee isA
- refrigerated truck-vehicle isA; small van-vehicle isA; loading platform-vehicle isA; box truck-vehicle isA
- vehicle-repair undergoes; repair-repair shop at; employee-vehicle took to repair shop
- planner-order assigns; order-vehicle assigned to
- driver-order completes; order-vehicle with
- order-customer client
- order-administrative staff placed with; order-partner company placed with
