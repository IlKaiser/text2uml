## Classes

- ManagementSystem — small exhibition management system, smooth exhibition operation support, exhibition follow-up support, piece-request log, coaching-relationship log.
- Museum — Louvre Museum in Paris, huge, large room count, many parallel exhibitions.
- Location — identified exhibition-capable site inside it, museum-inside-museum concept, spanning part/all floor or wing, exhibition series.
- Room — museum room, possible simultaneous exhibition follow-up, different advancement stages.
- Exhibition — actualOpeningDate, planningPhaseStart (>= 2 years before it), advancementStage, coordinator, desired item series.
- Employee — museum employee, coordinator role, junior role, senior coach role.
- DesiredExhibitionItem — desired item definition, examples (Van Gogh early-period item; pencil sketch plus paired painting; sunflower painting), availability mode (one unique candidate piece or several potential candidate pieces from different collectors).
- Piece — candidate exhibition piece, suitable source for desired item, possession by collector.
- Collector — candidate piece possessor, request source.
- PieceRequest — system-tracked request record, desired item, candidate piece, source collector.
- CoachingRelationship — system-tracked junior-to-senior coach assignment, knowledge transfer purpose.

## Relationships

- ManagementSystem to Exhibition, 1 -> 0..*, it supports their follow-up and smooth operation.
- ManagementSystem to PieceRequest, 1 -> 0..*, it logs them (requested piece, source collector).
- ManagementSystem to CoachingRelationship, 1 -> 0..*, it logs them (junior-to-senior coaching).
- Museum to Room, 1 -> 0..*, it has a large count of them.
- Museum to Location, 1 -> 0..*, it has them as identified exhibition-capable sites inside itself.
- Museum to Exhibition, 1 -> 0..*, it has many of them in parallel.
- Location to Exhibition, 1 -> 0..*, it has a developed series of them.
- Room to Exhibition, 1 -> 0..*, it can have several of them under simultaneous follow-up (different advancement stages).
- Exhibition to Employee, 1 -> 1, it has one coordinator (Museum employee).
- Exhibition to DesiredExhibitionItem, 1 -> 1..*, it first defines a series of them.
- DesiredExhibitionItem to PieceRequest, 1 -> 1..*, it has one request (unique available piece) or several requests (potential pieces, different collectors).
- PieceRequest to Piece, 1 -> 1, it names its requested candidate piece.
- PieceRequest to Collector, 1 -> 1, it names its source collector.
- Collector to Piece, 1 -> 0..*, it possesses candidate pieces.
- CoachingRelationship to Employee, 1 -> 1 junior and 1 -> 1 senior, it links a junior to its senior coach (knowledge transfer).
