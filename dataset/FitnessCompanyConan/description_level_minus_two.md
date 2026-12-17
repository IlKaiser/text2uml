## Classes
- Conan: fitness company; members, trainers
- Center: name (unique), address (atomic); in cities
- Room: number (unique in center), maximum capacity
- Person/people: first name, family name, birth date (combo unique); incl. members, prospects
- Trainer: diploma; incl. interns
- Session: date, starting hour; record information
- IndividualSession: no trainer
- GroupSession: type (aerobics, bodystyling)

## Relationships
- Center has one+ Room
- Person registers/participates in Session
- Trainer supervises GroupSession (exactly one)
- Session in Room of Center
- ≤1 session per start hour/day/room/center
