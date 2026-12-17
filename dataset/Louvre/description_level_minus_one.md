## Classes
- Museum: Louvre, Paris
- Location: floor/wing, level
- Exhibition: openingdate, stage, title, description
- Room
- RoomLocationAssignment
- Employee: coordinator, coach; junior/senior
- ExhibitionItem (desired item)
- Piece: candidate/potential/unique
- Collector

## Relationships
- Location holds/develops Exhibitions
- Location–Room (RoomLocationAssignment)
- Exhibition assigned Employee coordinator
- Exhibition defines ExhibitionItems
- ExhibitionItem sourced Piece from Collectors
- ExhibitionItem requests Pieces from Collector (tracked)
- Collector possesses candidate Pieces
- Employee coaches Employee (senior→junior)
