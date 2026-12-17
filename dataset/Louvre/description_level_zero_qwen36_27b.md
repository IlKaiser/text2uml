### Classes
Museum — huge facility, many rooms, Paris location
Location — spans parts or entire floors or wings, holds exhibitions
Exhibition — planning phase (starts >=2 years before opening), opening date, coordinator, desired items
Employee — coordinator role, junior/senior status, coach/coachee
DesiredItem — type/period specification, sourced candidates
Piece — unique or multiple candidates, requested status
Collector — possesses candidate pieces

### Relationships
Museum (1 -> 0..*) Location, (floor or wing sections), and it hosts parallel events.
Location (1 -> 0..*) Exhibition, (site-based series), and their planning phases start at least two years before opening dates.
Exhibition (1 -> 1) Employee, (coordinator role), managing its desired items.
Exhibition (1 -> 0..*) DesiredItem, (type or period specs), and they require sourced candidates.
DesiredItem (1 -> 0..*) Piece, (unique or multiple candidates), and requested units per collector are tracked.
Piece (0..* -> 1) Collector, (candidate holders), and it supplies the artifact for display.
Employee (0..* -> 1) Employee, (junior-senior links), and it fosters knowledge transfer.
