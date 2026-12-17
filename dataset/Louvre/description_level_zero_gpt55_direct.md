## Classes

- Museum — Louvre Museum in Paris, huge, large number of rooms, parallel exhibitions.
- ManagementSystem — little management system, exhibition follow-up, smooth running, request tracking, coaching relationship tracking.
- Room — museum room, single-room simultaneous exhibition follow-up context.
- Location — identified exhibition-holding place inside Museum, “museum inside the museum”, extent examples: part of floor, entire floor, part of wing, entire wing.
- Exhibition — actual opening date, planning phase start at least two years earlier, stage of advancement, coordinator, topic example: Vincent Van Gogh.
- DesiredExhibitionItem — desired item specification; examples: early-period item, pencil drawing plus corresponding painting, sunflower painting.
- Piece — suitable/candidate piece; availability per item: one unique piece or several potential pieces; example: several Van Gogh “Sunflower” paintings.
- Collector — possessor of candidate pieces.
- Request — tracked item request record: desired item, piece, collector.
- Employee — museum employee, coordinator role, junior role, senior coach role.

## Relationships

- Museum — ManagementSystem, 1 -> 1 (required system for exhibition smoothness).
- Museum — Room, 1 -> many (large room count).
- Museum — Location, 1 -> 1..* (identified set inside it, exhibition capacity).
- Museum — Exhibition, 1 -> 0..* (many in parallel possible in it).
- ManagementSystem — Exhibition, 1 -> 0..* (follow-up across stages, smooth-running support).
- Room — Exhibition, 1 -> 0..* (single room, several exhibitions possible, simultaneous follow-up, different advancement stages).
- Location — Exhibition, 1 -> 1..* (series per location).
- Exhibition — Employee, 1 -> 1 (coordinator; employee side 0..* exhibitions).
- Exhibition — DesiredExhibitionItem, 1 -> 1..* (series of desired items).
- DesiredExhibitionItem — Piece, 1 -> 1..* (candidate/suitable pieces; exactly 1 unique piece for some items; several potential pieces for other items; different collectors possible).
- Collector — Piece, 1 -> 0..* (possession of candidate pieces).
- DesiredExhibitionItem — Request, 1 -> 0..* (piece request records per item).
- Request — Piece, 1 -> 1 (requested piece).
- Request — Collector, 1 -> 1 (source collector for requested piece).
- ManagementSystem — Request, 1 -> 0..* (piece-request tracking: item + piece + collector).
- Employee (senior coach) — Employee (junior), 1 -> 0..* (per junior: exactly 1 senior; coaching relationship; knowledge transfer; ManagementSystem tracking).
