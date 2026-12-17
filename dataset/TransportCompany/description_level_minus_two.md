## Classes
- Employee: name, socialSecurityNumber
- Driver (Employee)
- Planner (Employee): username, password
- AdministrativeStaff (Employee): username, password, fieldOfActivity
- Customer: name, billingAddress
- Vehicle: licensePlateNumber, mileage; RefrigeratedTruck, SmallVan, LoadingPlatform, BoxTruck
- RepairShop: name, address
- Repair: duration, cost
- Order: comment, startTime, finishTime, pickUpAddress, deliveryAddress
- PartnerCompany: name, address

## Relationships
- employs Employee
- Repair: Vehicle, RepairShop, Employee took vehicle
- Planner assigns Order to Vehicle
- Order assigned to Driver
- Driver completes Order with Vehicle
- Customer client of Order
- Order placed with AdministrativeStaff or PartnerCompany
- Order needs Vehicle type
