## Classes

- Boeing — aircraft seller, contract-based sales process owner, salesperson availability assurance, airline mother-daughter relationship tracking.
- Aircraft — expensive-to-build airplane product, on-demand build only, demo-version exception out of scope.
- AirlineCompany — customer/client airline, original buyer role, possible mother airline, daughter airline, partner airline.
- Contract — sales agreement with an airline company, long-term, global common elements across its acquisitions (delivery conditions, legal aspects, etc.).
- Acquisition — airplane acquisition under a contract, airplane-specific details (chosen model, negotiated price, chosen options & customizations, delivery date).
- AirplaneModel — chosen model of airplane for an acquisition.
- Employee — Boeing employee, salesperson role for contract management.

## Relationships

- Boeing -> AirlineCompany (1 -> 0..*), aircraft sales to customer airlines, contract-regulated sales.
- AirlineCompany -> Contract (1 -> 0..*; reverse 1), customer/client contract relation, sales agreement before aircraft build.
- Contract -> Acquisition (1 -> 1..*; reverse 1), single contract may consist of several airplane acquisitions, common contract elements across them.
- Acquisition -> Aircraft (1 -> 1), one airplane per acquisition, on-demand build, demo-version exception out of scope.
- Acquisition -> AirplaneModel (1 -> 1; reverse 0..*), chosen model for its airplane.
- Contract -> Employee (1 -> 1 current salesperson; reverse 0..* contracts), Boeing salesperson management, assignment change over time, always one salesperson available for the client.
- AirlineCompany (mother) -> AirlineCompany (daughter/partner) (0..* -> 0..*), Boeing tracking as much as possible, main airline and low-cost daughter example.
- AirlineCompany -> Aircraft (1 original buyer -> 0..* sold aircrafts), possible shift to partner airlines of original buyer, Boeing tracking.
