## Classes

- City — public bus-system owner, BTMS user.
- BTMS — day-to-day public bus activity support; driver name tracking; unique driver ID auto-assignment; current version driver/bus add-delete only, no driver/bus information update; sick-leave and repair-shop indication; daily overview support.
- CityStaff — route-number setting, bus-route assignment, driver schedule posting, driver-shift assignment.
- BusDriver — name, unique ID, sickLeave flag, scheduling eligibility.
- BusRoute — unique routeNumber, city-staff-set number, maximum 9999, daily shift set.
- Bus — unique licencePlate, plate length ≤10 characters inclusive, repairShop flag, route-assignment eligibility.
- Shift — type {morning, afternoon, night}, route shift.
- BusRouteAssignment — assignment day, bus-route pairing, city-staff assignment, horizon ≤1 year ahead.
- DriverSchedule — posted driver schedule, horizon ≤1 year ahead, shift entries.
- DriverShiftAssignment — day, driver, shift, particular bus, city-staff assignment, no driver daily shift-count limit, simultaneous shift assignment allowed.
- DailyOverview — given day, route numbers, assigned bus licence plates, entered shifts, assigned driver IDs/names, sick-driver highlights, repair-shop bus highlights.

## Relationships

- City — BTMS, 1 -> 1 (uses it for the city public bus system and day-to-day activity simplification).
- BTMS — BusDriver, 1 -> 0..* (keeps name, auto-assigns unique ID, supports add/delete only, no information update, sickLeave=true prohibits scheduling).
- BTMS — Bus, 1 -> 0..* (identifies it by unique licencePlate, supports add/delete only, no information update, repairShop=true prohibits route assignment).
- CityStaff — BusRoute, 1 -> 0..* (sets routeNumber, unique, maximum 9999).
- CityStaff — BusRouteAssignment, 1 -> 0..* (creates it up to 1 year ahead).
- BusRouteAssignment — BusRoute, 0..* -> 1 (per day, route has 0..* buses).
- BusRouteAssignment — Bus, 0..* -> 1 (per day, bus has 0..1 route; different days may reference different routes; repairShop=false).
- CityStaff — DriverSchedule, 1 -> 0..* (posts it up to 1 year ahead).
- DriverSchedule — DriverShiftAssignment, 1 -> 0..* (entered shift entries for bus drivers).
- CityStaff — DriverShiftAssignment, 1 -> 0..* (assigns driver to shift, particular bus, particular day).
- BusRoute — Shift, 1 -> 3 (exact types: morning, afternoon, night).
- DriverShiftAssignment — Shift, 0..* -> 1 (one route shift per entry).
- DriverShiftAssignment — Bus, 0..* -> 1 (particular bus per entry).
- BusDriver — DriverShiftAssignment, 1 -> 0..* (sickLeave=false; no shifts-per-day restriction; two shifts at the same time allowed).
- BTMS — DailyOverview, 1 -> 0..* (provides it per given day).
- DailyOverview — BusRoute, 1 -> 0..* (given day, routeNumber shown per route).
- DailyOverview — BusRouteAssignment, 1 -> 0..* (given day, licencePlate shown per assigned bus).
- DailyOverview — DriverShiftAssignment, 1 -> 0..* (given day, entered shifts shown).
- DailyOverview — BusDriver, 1 -> 0..* (given day, ID/name shown for assigned drivers; sickLeave=true highlight).
- DailyOverview — Bus, 1 -> 0..* (given day, repairShop=true highlight for assigned buses).
