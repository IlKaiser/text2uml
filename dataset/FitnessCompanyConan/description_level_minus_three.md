## Classes
- Conan: fitness company
- Center: name (unique, e.g. Fitplaza, my6pack), address (atomic); in cities
- Room: number (unique within Center), maximum capacity
- Person: first name, family name, birth date (combo unique); prospects
- Trainer: diploma; interns
- Session: date, starting hour
- individual session: no trainer
- group session: type (aerobics, bodystyling)

## Relationships
- Center has 1+ Room
- member participates in Session (individual/group); may participate in 0
- Trainer is-a Person; supervises group session (exactly 1); may supervise 0
- Session in Room of Center
- ≤1 Session per date+start hour+room+center
