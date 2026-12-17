## Classes
- Museum
- Location
- Exhibition: opening date
- Employee (coordinator; junior/senior)
- ExhibitionItem
- Piece
- Collector

## Relationships
- Museum 1 — Location 1..* holds
- Location 1 — Exhibition 0..* series
- Exhibition 1 — Employee 1 coordinator
- Exhibition 1 — ExhibitionItem 1..* desired
- ExhibitionItem 1 — Piece 1..* candidate
- Piece 1..* — Collector 1 possesses
- ExhibitionItem 1 — Collector 1..* requested
- Employee senior 1 — Employee junior 0..* coaching
