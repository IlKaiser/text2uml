## Classes

City — public bus system owner, BTMS user for day-to-day bus activities.  
BTMS — driver name tracking, automatic driver ID assignment, bus/driver adding and deleting support, no bus/driver information updates, sick-leave and repair-shop indicators, given-day overview, highlighting for current sick drivers and current repair-shop buses.  
CityStaff — route-number determination, bus-to-route assignment, driver-schedule posting, driver-to-shift assignment.  
Driver — name, unique ID (automatic by BTMS), sick-leave status.  
BusRoute — unique number (determined by city staff, maximum 9999).  
Bus — unique licence plate (up to 10 characters, inclusive), repair-shop status.  
Schedule — posted driver schedule, up to one year in advance.  
Shift — morning, afternoon, night; entered for a route, bus, driver, day.  
Overview — given-day display of route numbers, assigned-bus licence plates, entered shifts, assigned-driver IDs and names, status highlighting.

## Relationships

City — BTMS, 1 -> 1, it uses it to simplify day-to-day public bus-system activities.  
BTMS — Driver, 1 -> 0..*, it tracks their names, auto-assigns their unique IDs, supports their adding/deleting, no information updates.  
BTMS — Bus, 1 -> 0..*, it supports their adding/deleting, no information updates, repair-shop indication.  
CityStaff — BusRoute, 1 -> 0..*, they determine its unique number.  
CityStaff — BusRoute/Bus, 1 -> 0..*, they assign buses to routes up to one year in advance.  
BusRoute — Bus, per day 1 -> 0..*, several buses may be assigned to it; each bus has 0..1 route per day, different routes on different days possible, no assignment during its repair-shop status.  
CityStaff — Schedule, 1 -> 0..*, they post it for bus drivers up to one year in advance.  
BusRoute — Shift, 1 -> 3, its shifts are morning, afternoon, night.  
CityStaff — Driver/Shift/Bus, 1 -> 0..*, they assign a driver to a shift for a particular bus on a particular day.  
Driver — Shift, per day 1 -> 0..*, no restriction on number of shifts, two simultaneous shifts possible, no scheduling during sick-leave status.  
Overview — BusRoute, given day 1 -> 0..*, it shows each route number.  
Overview — Bus, given day 1 -> 0..*, it shows licence plate numbers of assigned buses and highlights any current repair-shop bus.  
Overview — Shift, given day 1 -> 0..*, it shows entered shifts.  
Overview — Driver, given day 1 -> 0..*, it shows assigned-driver IDs and names and highlights any current sick driver.
