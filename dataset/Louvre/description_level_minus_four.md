## Classes
- Museum
- Location
- Exhibition: opening date, stage of advancement
- ExhibitionItem
- Piece
- Collector
- Employee

## Relationships
- Museum has Locations
- Location develops Exhibitions
- Exhibition-Employee: coordinator
- Exhibition defines ExhibitionItems
- ExhibitionItem requests Pieces from Collector
- Collector possesses candidate Pieces
- Employee coaches Employee (senior→junior)
