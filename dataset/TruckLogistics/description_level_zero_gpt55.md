## Classes

Location — address.  
Driver — first name, last name.  
Vehicle — vehicle number, supertype for its three types.  
Truck — its subtype, weight.  
Car — its subtype (passenger car), number of seats.  
Van — its subtype.  
Order — date of execution, managed.

## Relationships

Location–Driver, 1 -> 0..*, its drivers.  
It–Vehicle, 1 -> 0..*, its vehicles.  
Vehicle–Truck/Car/Van, specialization, its three types (trucks, cars, vans).  
Order–Driver, it 1 -> 1..* them (assigned drivers, execution by them), they 1 -> 0..1 it (maximum at any one time), carrying it out.  
It–Location, 1 -> 1 (origin).  
It–Location, 1 -> 1 (destination).  
Vehicle–Driver, it 1 -> 0..1 them (assigned driver), they 1 -> 0..* it (vehicles driven by them, system record).
