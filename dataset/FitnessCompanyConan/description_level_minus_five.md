## Classes
- Center: name (unique), address (atomic)
- Room: number (unique within center), maximum capacity
- Person: first name, family name, birth date (combo unique)
- Trainer (Person): diploma
- Session: date, starting hour
- IndividualSession (Session): no trainer
- GroupSession (Session): type

## Relationships
- Center 1 — Room 1..*
- Room 1 — Session 0..* (per room+day+hour ≤1)
- Person 0..* — IndividualSession 0..* participate
- Person 0..* — GroupSession 0..* participate (prospects 0)
- Trainer 1 — GroupSession 0..* (interns 0)
- Person 1 — Trainer 0..1
- Session 1 — IndividualSession 0..1
- Session 1 — GroupSession 0..1
