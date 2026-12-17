Classes
FitnessCenter — unique name, atomic address
Room — unique number within center, maximum capacity
Person — first name, family name, birth date (unique combination)
Trainer — diploma
Session — date, starting hour
GroupSession — type
IndividualSession — (no trainer)

Relationships
FitnessCenter (1) -> Room (1..*), center with its rooms.
Person (0..*) -> Session (0..*), person associated with it, prospects (unregistered).
Trainer (0..*) -> GroupSession (1), trainer (diploma recorded) supervising it, each group session (requirement for exactly one supervisor), interns (unassigned).
Room (0..*) -> Session (0..*), room assigned to it, constraint (at most one session per day per hour per room), allowance (simultaneous starts in different rooms or centers).
Session (1) -> GroupSession (1) or IndividualSession (1), session classified as it, group variant (type stored), individual variant (no trainer).
Person (0..*) -> Trainer (0..*), person (role overlap) with trainer status in one session while enrolled in it.
