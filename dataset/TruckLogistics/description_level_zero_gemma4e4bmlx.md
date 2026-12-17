Classes
Location — address, contains Drivers and Vehicles
Driver — first name, last name
Vehicle — vehicle number
Truck — weight
Car — number of seats
Van —
Order — origin location, destination location, date of execution
DailyPrice — date, price per liter

Relationships
Location 1 -> 0..* Driver
Location 1 -> 0..* Vehicle
Driver 1 -> 0..1 Order (assigned to them at any one time)
Order 1 -> 1 Location (origin)
Order 1 -> 1 Location (destination)
Vehicle 0..1 -> 1 Driver
DailyPrice relates to a specific Fuel and GasStation, identified by date
