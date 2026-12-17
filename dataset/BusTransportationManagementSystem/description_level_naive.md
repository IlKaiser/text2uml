A city uses the Bus Transportation Management System (BTMS) to simplify the day-to-day operations of its public bus system.

**Core entities**

- **Driver:** The BTMS stores a driver's name and automatically assigns each driver a unique ID.
- **Bus route:** Identified by a unique number set by city staff, up to a maximum of 9999.
- **Bus:** Identified by its unique licence plate, which may be up to 10 characters long.

**Scheduling**

Up to a year in advance, city staff assigns buses to routes. Per day, a route may have several buses assigned, but each bus serves at most one route. A bus may serve different routes on different days.

Also up to a year in advance, city staff posts the driver schedule. Each route has three shifts per day: morning, afternoon, and night. City staff assigns a driver to a shift for a particular bus on a particular day. There are no restrictions on the number of shifts a driver may have per day—a driver may even be assigned to two shifts at the same time.

**Data management**

The current BTMS version does not support editing driver or bus information; only adding and deleting are supported. It does, however, allow marking a driver as on sick leave and a bus as in the repair shop. A driver on sick leave cannot be scheduled, and a bus in the repair shop cannot be assigned to a route.

**Daily overview**

For a given day, an overview lists, for each route number: the licence plate of each assigned bus, the entered shifts, and the IDs and names of the assigned drivers. Any driver currently on sick leave or bus currently in the repair shop is highlighted.
