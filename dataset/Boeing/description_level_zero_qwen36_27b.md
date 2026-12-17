### Classes
Boeing — seller, contract manager, relationship tracker
Aircraft — model, options & customizations, negotiated price, delivery date, built on demand
AirlineCompany — customer, mother-daughter relationships, partner airline tracking
Contract — global terms, delivery conditions, legal aspects, common elements across acquisitions
Acquisition — specific details, chosen model, negotiated price, chosen options & customizations, delivery date
Salesperson — contract manager, handles multiple contracts, always available for client

### Relationships
Boeing (1 -> 0..*) AirlineCompany, (seller, contract manager, relationship tracker).
Contract (1 -> 0..*) Acquisition, (global terms like delivery conditions and legal aspects, specific details per instance including model, price, options, and delivery date).
It (1 -> 1) Salesperson, (managed by the latter, assignment changes over time, constant availability ensured).
Salesperson (1 -> 0..*) it, (handles multiple instances, replaces prior assignees over time).
AirlineCompany (0..* -> 0..*) it, (mother-daughter links, partner airline tracking for shifted aircraft).
It (1 -> 1) it, (sales agreement prerequisite for on-demand aircraft construction).
Acquisition (1 -> 1) Aircraft, (triggers on-demand build after sales agreement, excludes demo versions).
