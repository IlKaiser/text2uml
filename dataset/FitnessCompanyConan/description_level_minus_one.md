## Classes
- Center: name (unique), address (atomic), city
- Room: roomnr (unique in Center), maxcapacity
- Person: firstname, lastname, birthdate (combo unique)
- Trainer (Person): diploma
- Session: date, startdatetime (starting hour)
- IndividualSession (no trainer)
- GroupSession: type

## Relationships
- Center has 1+ Room
- Person participates in Session (individual/group)
- Trainer supervises GroupSession (exactly 1)
- Person=trainer in one, participant in another
- Session in Room of Center
- ≤1 session per Room/Center at date+startdatetime
- prospects: no sessions; interns: no supervised GroupSession
