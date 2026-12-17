### Classes
Driver — name, social security number
Employee — name, social security number
Planner — name, social security number, username, password
Administrative Staff — name, social security number, username, password, field of activity
Customer — name, billing address
Vehicle — type (refrigerated truck, small van, loading platform, box truck), license plate number, mileage
RepairShop — name, address
Repair — duration, cost, employee reference, repair shop reference
Order — comment, package size, start time, finish time, pick-up address, delivery address
PartnerCompany — name, address

### Relationships
Driver (1) -> Order (0..*), assigned to it, with start and finish times recorded.
Planner (1) -> Order (0..*), (vehicle assignment tracked), (required vehicle type determined for it).
Order (1) -> Vehicle (1), (completion details logged for it).
Order (1) -> Customer (1), (pick-up and delivery addresses stored for it).
Order (1) -> Administrative Staff (0..1) or PartnerCompany (0..1), (package size captured for it).
Customer (1) -> Order (0..*), (transport request initiated for it).
Vehicle (1) -> Repair (0..*), (duration and cost logged for it).
Repair (1) -> RepairShop (1), (name and address recorded for it).
Repair (1) -> Employee (1), (transport employee noted for it).
