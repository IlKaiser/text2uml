## Classes
- Center: name (unique), address (atomic), city
- Room: number (unique within Center), maximum capacity
- Person: first name, family name, birth date (combination unique); prospects have no sessions
- Trainer: diploma; subtype Person; interns supervise no group sessions
- Session: date, starting hour
- IndividualSession: subtype Session, no trainer
- GroupSession: subtype Session, type (aerobics, bodystyling)

## Relationships
- Center has one-or-more Room
- Room holds Session (≤1 per start hour/day/Room/Center)
- Person participates IndividualSession
- Person participates GroupSession
- Trainer supervises GroupSession (exactly one Trainer per GroupSession)
