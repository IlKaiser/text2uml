## Classes
- Bus Transportation Management System (BTMS): add/delete only (no update); indicates sick leave, in repair shop
- Driver: ID (unique, auto), name, sick leave
- Bus Route: number (unique, city staff, max 9999)
- Bus: licence plate (unique, ≤10 chars), in repair shop
- Shift: morning shift, afternoon shift, night shift (per route)
- assignment
- city staff

## Relationships
- city staff assigns Bus→Route (≤1yr advance; several buses/route/day; bus ≤1 route/day, different routes different days)
- city staff posts schedule: assignment Driver→Shift for Bus on day (≤1yr advance; no limit shifts/day; two shifts same time possible)
- sick Driver→can't be scheduled; Bus in repair shop→can't be assigned
- overview per day per route number: licence plate of assigned buses, shifts, IDs+names of drivers; highlights sick driver/repair shop bus
