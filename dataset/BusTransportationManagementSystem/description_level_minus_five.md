## Classes
- Driver: ID (unique, auto-assigned), name, onSickLeave
- Bus: licencePlate (unique, ≤10 chars), inRepairShop
- BusRoute: number (unique, city staff-set, ≤9999)
- Shift: shiftType (morning/afternoon/night), day
- CityStaff

## Relationships
- CityStaff 1 — many Bus-BusRoute assignment/day (≤1yr advance)
- Bus 1 — 0..1 BusRoute per day; diff days diff routes
- BusRoute 1 — several Bus per day
- BusRoute 1 — 3 Shift (morning/afternoon/night)
- Shift 0..* — 1 Bus (particular day)
- CityStaff 1 — many Shift (no limit/day, even 2 same time, ≤1yr advance)
- Driver 1 — 0..* Shift; onSickLeave Driver not scheduled
- inRepairShop Bus not assigned BusRoute
- CityStaff add/delete Driver, Bus (no update)
