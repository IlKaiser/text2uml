## Classes

- **BTMS** — system for city public bus day-to-day activities
- **Driver** — name, unique ID (auto-assigned), sick leave flag, add/delete only (no update)
- **BusRoute** — unique number (city staff determined, max 9999)
- **Bus** — unique licence plate (up to 10 chars inclusive), repair shop flag, add/delete only (no update)
- **CityStaff** — assigns buses to routes, posts driver schedules, assigns drivers to shifts
- **Shift** — type: morning, afternoon, or night (one of each per route)
- **Overview** — daily per-route display of assigned bus licence plates, entered shifts, driver IDs and names; sick drivers or buses in repair are highlighted

## Relationships

- CityStaff assigns Bus to BusRoute up to a year in advance, several of them per route per day (1 -> 0..*), each at most one route per day (1 -> 0..1), different routes on different days.
- It posts schedule for Driver up to a year in advance (1 -> 0..*).
- BusRoute contains Shift, one morning, one afternoon, one night (1 -> 3).
- It assigns Driver to Shift for a particular Bus on a particular day, no limit on shifts per driver per day, even two at the same time (0..* -> 0..*).
- If on sick leave, they cannot be scheduled.
- If in repair shop, it cannot be assigned to a route.
- Overview displays per day per route: assigned bus licence plates, entered shifts, driver IDs and names, highlighting sick ones or those in repair.
