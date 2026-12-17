Classes
Museum — large number of rooms
Location — holds exhibitions (inside a Museum)
Exhibition — requires planning phase starting two years prior to opening date, tracked in stages of advancement
Employee — coordinator role, junior employee, senior employee
DesiredItem — defined for an Exhibition
Piece — candidate piece, unique or multiple availability
Collector — possesses pieces

Relationships
Museum -> Location (1 -> 0..*)
Location -> Exhibition (1 -> 0..*), holding exhibitions
Exhibition -> Employee (1 -> 1), being coordinated by
Exhibition -> DesiredItem (1 -> 1..*)
DesiredItem -> Piece (1 -> 1..*), requesting pieces from a Collector
Piece -> Collector (1 -> 0..*)
Employee <-> Employee (coaching relationship tracked by the system)
