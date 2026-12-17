## Classes
- Location — address; drivers; vehicles.
- Driver — first name; last name; order assignee; vehicle driver.
- Vehicle — vehicle number; type: truck, car, or van.
- Truck — vehicle type; weight.
- Car — passenger car type; number of seats.
- Van — vehicle type.
- Order — managed order; date of execution; origin; destination; assigned driver(s).

## Relationships
- Location — Driver, 1 -> 0..* (it consists of drivers).
- Location — Vehicle, 1 -> 0..* (it consists of vehicles).
- Truck — Vehicle, is-a (truck type).
- Car — Vehicle, is-a (car/passenger car type).
- Van — Vehicle, is-a (van type).
- Order — Location, 1 -> 1 (origin).
- Order — Location, 1 -> 1 (destination).
- Order — Driver, 1 -> 1..* (assigned drivers, execution by drivers; Driver -> Order, 1 -> 0..1 at any one time).
- Driver — Vehicle, Driver -> Vehicle, 1 -> 0..*; Vehicle -> Driver, 1 -> 0..1 (system record of vehicle drivers; vehicle assignment up to one driver).
