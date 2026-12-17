Classes
Customer — client, insured event sender
Broker — registered in system, assigned to a customer
Policy — type(s), price, insurance product
Contract — preliminary/final status, signed by parties
ClaimCase — case file, material damage, physical damage
Estimator — assesses cases, area of expertise
Compensation — refund amount, eligible costs

Relationships
Broker -> Customer (1 -> 0..*), assigned to its files
Broker -> Policy (1 -> 0..*), indicates types for signing
Customer <-> Contract (1 -> 1), signs the agreement
Contract -> Policy (1 -> 1), is an insurance product
Customer -> ClaimCase (1 -> 0..*), sends a claim
ClaimCase <-> Estimator (1 -> 1..*), requires assessment by them
Estimator -> Compensation (1 -> 1), determines eligible costs based on its reports, whose reports must be stored for at least one year after payment.
