## Classes
- driver: ID (unique, auto), name, onsickleave
- busvehicle: licenceplate (unique, ≤10 chars), inrepairshop
- busroute: number (unique, ≤9999, city staff)
- shift: morning/afternoon/night per route
- CityStaff

## Relationships
- routeassignment: CityStaff assigns busvehicle→busroute per day (≤1yr advance; several buses/route/day; bus ≤1 route/day, diff routes diff days)
- driverschedule: CityStaff assigns driver→shift for busvehicle on day (≤1yr advance; no limit shifts/day; may assign 2 shifts same time)
- onsickleave driver not scheduled; inrepairshop busvehicle not assigned
- overview per day per route: licenceplate, shifts, driver IDs+names; highlights sick driver/repair bus
- BTMS add/delete only, no update
