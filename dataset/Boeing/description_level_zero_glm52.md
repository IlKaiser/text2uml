## Classes

- **Boeing** — aircraft manufacturer, seller to airline companies.
- **Aircraft** — built on demand after a sales agreement (demo versions out of scope).
- **AirlineCompany** — customer, may participate in mother-daughter relationships.
- **Contract** — common elements across acquisitions (delivery conditions, legal aspects), long term, always has an assigned salesperson.
- **Acquisition** — specific details: chosen model, negotiated price, options & customizations, delivery date.
- **Employee** — can act as salesperson for several contracts, assignment may change over time.

## Relationships

- Boeing sells Aircraft to AirlineCompany (1 -> 0..*).
- AirlineCompany holds Contracts (1 -> 0..*), each regulating sales with that airline.
- Contract consists of Acquisitions (1 -> 0..*), each representing one airplane purchase with specific details.
- Contract managed by Employee as salesperson (0..* -> 1), with the assigned salesperson changing over time but always one available.
- AirlineCompany has mother-daughter relationship with AirlineCompany (0..1 -> 0..*), tracked to monitor whether sold aircraft shift to partner airlines.
