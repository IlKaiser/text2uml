## Classes
- Driver: ID (unique, auto), name, sickleave
- Bus: licenceplate (unique, ≤10 chars), inrepairshop
- Busroute: number (unique, ≤9999, city staff)
- Shift: morning shift, afternoon shift, night shift
- CityStaff
- BTMS

## Relationships
- CityStaff assigns Bus to Busroute (≤1yr advance, several Bus/Busroute/day, Bus ≤1 Busroute/day, varies by day)
- Busroute has Shift: morning shift, afternoon shift, night shift
- CityStaff assigns Driver to Shift for Bus per day (no limit/day, two shifts same time allowed)
- sickleave Driver not scheduled to Shift
- inrepairshop Bus not assigned Busroute
- BTMS add/delete Driver, Bus (no update)
- BTMS overview: Busroute number, Bus licenceplate, Shift, Driver ID+name; sick Driver/repair Bus highlighted
