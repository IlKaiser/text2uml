**Classes**
- Helping Hands Store (H2S) — multi-city operation, independent location management, online pickup and delivery service provision
- Resident — name, street address, phone number, optional email address, item description, morning weekday item placement outside front door
- Scheduled Pickup — 8:00–14:00 time window, weekday morning execution, street address location
- Pickup Vehicle — fleet membership, available storage space capacity
- Volunteer Driver — available day indication, weekday route adherence, article and food drop-off responsibility
- Pickup Route — per-vehicle-per-weekday determination, storage space and item dimension/weight accounting
- Second Hand Article — quality examination target, RFID tagging candidate, description verification subject, category assignment recipient
- Non-perishable Food — direct food bank transfer item, zero H2S post-transfer involvement
- Food Bank — non-perishable food reception point, independent item management
- Distribution Center — article reception facility, selective city additional service provider
- H2S Employee — on-site article quality examiner, RFID tagger, description verifier, category assigner, client caller, delivery arranger
- Category — 134-type standard list member, article classification label
- Client — remote article recipient, category need specifier, home address delivery target
- Delivery — client home address destination, pre-route volunteer driver execution, final logistics step

**Relationships**
- Helping Hands Store (H2S) (1) -> City (0..*), (independent location management), (online service provision), it operates across multiple municipalities.
- Resident (1) -> Scheduled Pickup (0..*), (name/address/phone/email/description input), (morning item placement outside front door), they schedule each request online.
- Scheduled Pickup (1) -> Pickup Route (1), (8:00–14:00 time window), (vehicle storage and item dimension/weight consideration), it dictates daily collection timing.
- Volunteer Driver (1) -> Pickup Vehicle (1), (available day indication), (weekday route adherence), (distribution center article drop-off and food bank food drop-off), driving the assigned fleet unit, they follow the path.
- Pickup Route (1) -> Scheduled Pickup (0..*), (per-vehicle-per-weekday determination), (available storage space and item dimension/weight accounting), it links multiple collections.
- Non-perishable Food (0..*) -> Food Bank (1), (direct driver drop-off), (zero H2S involvement post-transfer), they bypass the distribution center.
- H2S Employee (1) -> Distribution Center (1), (on-site work location), (received article quality examination), (usable item RFID tagging), (resident description verification), (134-category list assignment), they process daily arrivals.
- Second Hand Article (1) -> Category (1), (employee-driven assignment), (134-type standard list selection), (RFID tag application upon quality approval), it receives classification.
- Distribution Center (1) -> Client (0..*), (selective city service availability), (article need indication reception), (end-of-day employee call initiation), (home address delivery triggering), it serves remote recipients.
- Client (1) -> Category (0..*), (needed type specification), (relevant daily drop notification reception), (conditional delivery requirement), they specify preferences online.
- it (1) -> Delivery (0..*), (client home address arrangement), (pre-route volunteer driver execution), (final logistics coordination), they manage dispatch.
- Delivery (1) -> Volunteer Driver (1), (pre-pickup execution timing), (service cycle completion), it fulfills the order.
