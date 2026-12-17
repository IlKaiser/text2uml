## Classes
- FitnessCompany — name “Conan”, database scope (members, trainers, session participation, session supervision), center operator.
- FitnessCenter — unique name (examples: Fitplaza, my6pack), atomic address, city presence.
- Room — number (unique within its center; examples: 1, 2, 3), maximum capacity.
- Person — first name, family name, birth date, unique composite identity (first name + family name + birth date), roles (member, participant, prospect, trainer).
- Trainer — Person role/subtype, diploma, intern possibility.
- Session — date, start hour, center, room, subtype (individual or group).
- IndividualSession — Session subtype, no-trainer constraint.
- GroupSession — Session subtype, type (examples: aerobics, bodystyling), exact-one-trainer constraint.

## Relationships
- FitnessCompany — FitnessCenter, 1 -> 1..*, it operates them (various centers, various cities).
- FitnessCenter — Room, 1 -> 1..*, it has them (room -> it = 1; room number unique within it).
- FitnessCenter — Session, 1 -> 0..*, it hosts them (session -> it = 1; registrations across different ones).
- Room — Session, 1 -> 0..*, it contains them (session -> it = 1; its center = their center; date + start hour + center + room -> 0..1 session; same date/hour valid across different rooms or centers).
- Person — Trainer, 1 -> 0..1, it may hold that role (role -> it = 1; diploma on role; same one as trainer in one session and participant in another).
- Session — IndividualSession, 1 -> 0..1, it may use this subtype (subtype -> it = 1; subtype set complete/exclusive with the other subtype).
- Session — GroupSession, 1 -> 0..1, it may use this subtype (subtype -> it = 1; subtype set complete/exclusive with the other subtype).
- Person — Session, 0..* -> 0..*, they register for/participate in them (individual or group; different centers; per-person minimum 0, prospects; participant role independent of trainer role).
- Trainer — GroupSession, 1 -> 0..*, it supervises them (each one supervised by exactly one trainer; its supervision minimum 0, interns).
- IndividualSession — Trainer, 1 -> 0, it has no trainer/supervision.
