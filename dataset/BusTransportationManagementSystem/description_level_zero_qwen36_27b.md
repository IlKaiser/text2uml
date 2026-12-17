### Classes
Driver — name, auto-assigned unique ID, sick leave flag
BusRoute — unique number (max 9999), city staff determined
Bus — unique licence plate (max 10 characters), repair shop flag
Shift — morning/afternoon/night type, daily assignment target
Overview — daily display of route numbers, licence plates, shifts, driver IDs/names, (sick drivers or vehicles in repair highlighted)
BTMS — system controller, add/delete support only

### Relationships
BusRoute (1 -> 0..*) assigns Bus, up to a year in advance, several per day, each limited to one route per day, it blocks assignment for vehicles in the repair shop.
BusRoute (1 -> 1..3) contains Shift, morning/afternoon/night types, it posts schedules up to a year in advance.
Shift (1 -> 1) assigns Driver, no daily limit, simultaneous shifts allowed, blocking scheduling for personnel on sick leave.
Shift (1 -> 1) targets Bus, particular vehicle on particular day, it links to the daily overview display.
Overview (0..* -> 1) aggregates BusRoute, Bus, Shift, Driver information, route numbers, licence plates, IDs/names, it highlights sick drivers or vehicles in repair.
BTMS (1 -> 0..*) manages Driver, Bus, it supports add/delete only, updates unsupported.
