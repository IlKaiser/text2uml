## Classes
- Employee: firstname, lastname, name, ssn, socialSecurityNumber
- Driver (Employee)
- Planner (Employee): username, password
- AdministrationEmployee/administrativeStaff (Employee): fieldOfActivity
- OtherEmployee (Employee)
- Customer: name, billingAddress
- Vehicle: licensePlateNumber, milage, mileage; refrigeratedTruck, smallVan, loadingPlatform, boxTruck
- RepairShop: name, address
- Repair: duration, cost, date
- Order: comment, startTime, endtime, finishTime, pickupAddress, deliveryAddress, packetsize, packageSize
- PartnerFirm/partnerCompany: name, address

## Relationships
- Employee employed by company
- Vehicle undergoes Repair at RepairShop; Employee took vehicle to RepairShop
- Planner assigns Order to Vehicle; determines Vehicle type
- Driver completes Order with Vehicle
- Order client Customer
- Order placed with administrationEmployee or PartnerFirm
