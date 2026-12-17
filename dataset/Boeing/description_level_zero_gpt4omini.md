## Classes
- Boeing — sells aircrafts, manages contracts.
- AirlineCompany — has mother-daughter relationships, may acquire several airplanes.
- Contract — regulates sales, consists of several acquisitions, managed by a salesperson.
- Acquisition — has specific details (model, price, options, delivery date).
- Salesperson — manages contracts, can act for several contracts.

## Relationships
- Boeing sells many Aircrafts (1 -> 0..*).
- Contract regulates many Acquisitions (1 -> 1..*).
- Acquisition has one specific Aircraft (1 -> 1).
- Contract is managed by one Salesperson (1 -> 1).
- Salesperson can manage many Contracts (1 -> 0..*).
- AirlineCompany may have many related AirlineCompanies (1 -> 0..*).
