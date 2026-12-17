## Classes
- System: BTMS; add/delete Driver & Bus (no update)
- Driver: ID (unique, auto), name, sickLeave
- Bus: licencePlate (unique, ≤10 chars), inRepairShop
- Route: number (unique, city staff, max 9999)
- Shift: morning, afternoon, night
- CityStaff

## Relationships
- CityStaff assigns Bus to Route (per day, up to 1 year advance; several buses/route/day; bus ≤1 route/day, different routes different days)
- CityStaff posts schedule / assigns Driver to Shift for Bus on a day (no limit/day; even 2 shifts same time)
- Route has morning/afternoon/night Shift
- Driver sickLeave → not scheduled
- Bus inRepairShop → not assigned to Route
- Overview per day/route: licencePlate, shifts, driver IDs+names; highlight sick driver / repair bus
