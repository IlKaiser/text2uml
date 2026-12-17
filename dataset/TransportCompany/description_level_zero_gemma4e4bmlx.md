Classes
Employee — name, social security number
Planner — username, password, field of activity
AdminStaff — username, password, field of activity
Customer — name, billing address
Vehicle — license plate number, mileage, type (refrigerated trucks, small vans, loading platforms, box trucks)
RepairShop — name, address
Order — comment, start time, finish time, package size, pick-up address, delivery address
PartnerCompany — name, address

Relationships
Customer 1 -> 1 Order (the client),
Driver 0..* -> 1 Order (assigned to them),
Planner 1 -> 1..* Order (who assigned it),
Order 1 -> 1 Vehicle (with which the driver completed it),
Order 1 -> 0..1 PartnerCompany (client who placed it),
Vehicle 1 -> 0..* RepairShop (which needs repair or inspection),
RepairShop 1 <- 1..* Vehicle (that requires service),
Employee 1 <- 1..* RepairShop (who took the vehicle to its location)
