## Classes

- FitnessCompany — name (“Conan”), database owner/operator.
- City — center-location role.
- FitnessCenter — unique name (e.g., Fitplaza, my6pack), atomic address.
- Room — number (unique within its center; e.g., 1, 2, 3), maximum capacity.
- Person — first name, family name, birth date; first name+family name+birth date unique; member/prospect/participant/trainer-capable role.
- Trainer — Person role, diploma.
- Session — date, starting hour, individual/group supertype.
- IndividualSession — Session subtype, no trainer.
- GroupSession — Session subtype, type (e.g., aerobics, bodystyling), trainer supervision.

## Relationships

- FitnessCompany to FitnessCenter, 1 -> 1..*, it operates them (Conan; various centers).
- City to FitnessCenter, 1 -> 1..*, it locates them (various cities; each center -> exactly 1 of it).
- FitnessCenter to Room, 1 -> 1..*, it has them (composition; their number unique within it).
- FitnessCenter to Session, 1 -> 0..*, it hosts them (different centers possible; each session -> exactly 1 of it).
- Room to Session, 1 -> 0..*, it contains them (each session -> exactly 1 of it; at most one individual or group session per center+room+date+starting hour; same date+starting hour possible in different rooms or different centers).
- Session to IndividualSession, 1 -> 0..1, subtype relation (this subtype -> exactly 1 of it; disjoint complete alternative with GroupSession; no trainer).
- Session to GroupSession, 1 -> 0..1, subtype relation (this subtype -> exactly 1 of it; disjoint complete alternative with IndividualSession; type stored).
- Person to Trainer, 1 -> 0..1, role/subtype (this role -> exactly 1 of them; diploma stored for it).
- Person to Session, 0..* -> 0..*, registration/participation (members/participants; prospects via 0 lower bound; individual or group sessions; different centers possible; trainer role independent, supervision in one session plus participation in another possible).
- Trainer to GroupSession, 1 -> 0..*, supervision (each group session -> exactly 1 of them; interns via 0 lower bound).
- IndividualSession to Trainer, 1 -> 0, no trainer/no supervision.
