## Classes
- Museum: Louvre, Paris, rooms, system
- Location: floor/wing part
- Exhibition: opening date, planning phase
- Employee: coordinator, junior, senior/coach
- ExhibitionItem (desired item); example: Van Gogh, early period, pencil drawing, painting, sunflower painting
- Piece: candidate/potential/unique
- Collector

## Relationships
- Location develops series of Exhibitions
- Exhibition assigned Employee as coordinator
- Exhibition defines ExhibitionItems
- ExhibitionItem sourced Piece(s) from Collectors
- Collector possesses candidate Pieces
- ExhibitionItem requests Pieces from Collector (tracked)
- Employee coaches Employee (junior←senior)
