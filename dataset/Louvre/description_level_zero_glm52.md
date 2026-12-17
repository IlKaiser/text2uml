## Classes

- **Museum** — Louvre in Paris, huge, large number of rooms.
- **Room** — inside it, holds exhibitions in parallel.
- **Exhibition** — planning starts at least two years before its opening date, different stages of advancement, organised in parallel.
- **Location** — inside it, can hold them, considered a museum inside the museum, spans part of or an entire floor or wing.
- **Employee** — museum employee.
- **ExhibitionItem** — desired item defined for an exhibition (e.g. one early-period item, one pencil drawing with corresponding painting, one sunflower painting).
- **Piece** — candidate piece sourced from collectors, some unique (one available), some with several potential ones from different collectors.
- **Collector** — possesses candidate pieces.
- **SeniorEmployee** — coaches junior ones.
- **JuniorEmployee** — assigned a senior one as coach.
- **System** — management system required to ensure they run smoothly.

## Relationships

- Museum has many Rooms (1 -> 0..*), able to hold several exhibitions in parallel.
- It organises Exhibitions (1 -> 0..*), in parallel.
- They hold Exhibitions (1 -> 0..*), with several in different stages of advancement (followed up simultaneously, even for a single one).
- It has Locations (1 -> 0..*), museums inside it (spans part of or an entire floor or wing).
- It develops a series of Exhibitions (1 -> 0..*).
- Each is assigned one Employee as coordinator (0..* -> 1).
- It defines a series of ExhibitionItems (1 -> 0..*).
- For each of them, a suitable Piece is sourced from Collectors (1 -> 0..*), some unique (one available), others with several potential ones from different collectors.
- They possess Pieces (1 -> 0..*).
- System tracks what pieces are requested from which of them for each ExhibitionItem.
- JuniorEmployee is assigned one SeniorEmployee as coach (0..* -> 1), tracked by it to foster knowledge transfer.
