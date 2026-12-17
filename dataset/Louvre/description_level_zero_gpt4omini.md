## Classes
- Louvre Museum — large number of rooms, manages exhibitions.
- Location — can hold exhibitions, spans part of or an entire floor or wing.
- Exhibition — assigned coordinator, has desired items, tracks requested pieces.
- Employee — serves as coordinator or coach, junior or senior role.
- Exhibition Item — defined desired item, sourced from collectors.
- Collector — possesses candidate pieces for exhibition items.

## Relationships
- Louvre Museum has many Locations (1 -> 0..*).
- Location hosts many Exhibitions (1 -> 0..*).
- Exhibition is assigned one Employee as coordinator (1 -> 1).
- Exhibition has many Exhibition Items (1 -> 0..*).
- Exhibition Item is sourced from many Collectors (1 -> 0..*).
- Employee coaches many junior Employees (1 -> 0..*).
